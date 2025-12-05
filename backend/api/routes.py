"""
API routes for TruthBot.

This module defines all HTTP API endpoints for the TruthBot application.
It handles requests for text analysis, image analysis, and fact-checking.

The module uses lazy loading for AI models - models are initialized on first
use rather than at application startup. This reduces startup time and memory
usage when certain features aren't needed.

Endpoints:
    GET  /api/              - Root endpoint with API information
    GET  /api/health         - Health check endpoint
    POST /api/analyze/text   - Analyze text for misinformation
    POST /api/analyze/image  - Analyze image for manipulation
    POST /api/fact-check     - Fact-check a specific claim
"""
from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from typing import Optional, List
import logging

from backend.models.text_analyzer import TextAnalyzer
from backend.models.image_analyzer import ImageAnalyzer
from backend.models.fact_checker import FactChecker
from backend.config import settings

logger = logging.getLogger(__name__)

# Create FastAPI router for API endpoints
# All routes defined here will be prefixed with /api when included in main app
router = APIRouter()

# Global analyzer instances (lazy loading)
# Models are initialized on first use to reduce startup time and memory usage
# In production, consider using dependency injection or a proper service layer
text_analyzer = None
image_analyzer = None
fact_checker = None


def get_text_analyzer():
    """
    Get or initialize the text analyzer instance.
    
    Uses lazy loading - the analyzer is only created when first needed.
    This saves memory and startup time if text analysis isn't used.
    
    Returns:
        TextAnalyzer: Initialized text analyzer instance
    """
    global text_analyzer
    if text_analyzer is None:
        # Initialize with GPU setting from configuration
        text_analyzer = TextAnalyzer(use_gpu=settings.use_gpu)
    return text_analyzer


def get_image_analyzer():
    """
    Get or initialize the image analyzer instance.
    
    Uses lazy loading - the analyzer is only created when first needed.
    Image models are large, so this saves significant memory.
    
    Returns:
        ImageAnalyzer: Initialized image analyzer instance
    """
    global image_analyzer
    if image_analyzer is None:
        # Initialize with GPU setting from configuration
        image_analyzer = ImageAnalyzer(use_gpu=settings.use_gpu)
    return image_analyzer


def get_fact_checker():
    """
    Get or initialize the fact checker instance.
    
    Uses lazy loading - the fact checker is only created when first needed.
    The fact checker uses HTTP clients, so this saves connection overhead.
    
    Returns:
        FactChecker: Initialized fact checker instance
    """
    global fact_checker
    if fact_checker is None:
        fact_checker = FactChecker()
    return fact_checker


# Request/Response Models
# These Pydantic models define the structure of API requests and responses
# They provide automatic validation and OpenAPI/Swagger documentation

class TextAnalysisRequest(BaseModel):
    """
    Request model for text analysis endpoint.
    
    Attributes:
        text: The text content to analyze for misinformation patterns.
            Maximum length is 5000 characters. Longer text will be truncated.
        include_fact_check: Whether to perform fact-checking on extracted claims.
            Requires GOOGLE_FACT_CHECK_API_KEY to be configured.
    """
    text: str = Field(..., description="Text content to analyze", max_length=5000)
    include_fact_check: bool = Field(False, description="Whether to include fact-checking")


class AnalysisResponse(BaseModel):
    """
    Standard response model for all analysis endpoints.
    
    Attributes:
        success: Whether the analysis completed successfully
        data: Analysis results dictionary containing detailed findings
        message: Optional human-readable message about the analysis
    """
    success: bool
    data: dict
    message: Optional[str] = None


# Routes
@router.get("/")
async def root():
    """
    Root endpoint providing API information.
    
    Returns basic information about the API including available endpoints.
    Useful for API discovery and health checks.
    
    Returns:
        dict: API information including version and available endpoints
    """
    return {
        "message": "TruthBot API - AI-powered misinformation detection",
        "version": "1.0.0",
        "endpoints": {
            "text": "/api/analyze/text",
            "image": "/api/analyze/image",
            "health": "/api/health"
        }
    }


@router.get("/health")
async def health_check():
    """
    Health check endpoint for monitoring and load balancers.
    
    Returns the status of the API and which models are currently loaded.
    Models are loaded lazily, so they may be None until first use.
    
    Returns:
        dict: Health status and model loading state
    """
    return {
        "status": "healthy",
        "models_loaded": {
            "text_analyzer": text_analyzer is not None,
            "image_analyzer": image_analyzer is not None,
            "fact_checker": fact_checker is not None
        }
    }


@router.post("/analyze/text", response_model=AnalysisResponse)
async def analyze_text(request: TextAnalysisRequest):
    """
    Analyze text content for misinformation patterns.
    
    This endpoint performs comprehensive text analysis including:
    - Claim extraction (identifying factual statements)
    - Sentiment analysis and emotional manipulation detection
    - Pattern detection (excessive caps, urgency language, etc.)
    - Optional fact-checking via Google Fact Check API
    
    The analysis uses multiple AI models:
    - BART-large-mnli for claim detection
    - RoBERTa for sentiment analysis
    - Sentence transformers for embeddings
    
    Args:
        request: TextAnalysisRequest containing:
            - text: The text to analyze (max 5000 chars)
            - include_fact_check: Whether to fact-check claims
    
    Returns:
        AnalysisResponse containing:
            - success: Boolean indicating success
            - data: Dictionary with analysis results including:
                - text_analysis: Detailed analysis results
                - fact_check: Fact-check results (if requested)
                - input_length: Length of input text
            - message: Success message
    
    Raises:
        HTTPException 400: If text is empty or too long
        HTTPException 500: If analysis fails
    """
    try:
        # Validate input - ensure text is not empty
        if not request.text or len(request.text.strip()) == 0:
            raise HTTPException(status_code=400, detail="Text cannot be empty")
        
        # Check text length against configured maximum
        if len(request.text) > settings.max_text_length:
            raise HTTPException(
                status_code=400, 
                detail=f"Text exceeds maximum length of {settings.max_text_length} characters"
            )
        
        # Get or initialize text analyzer (lazy loading)
        analyzer = get_text_analyzer()
        try:
            # Perform comprehensive text analysis
            # This includes claim extraction, sentiment analysis, and pattern detection
            analysis_result = analyzer.analyze(request.text)
        finally:
            # Clear GPU cache after analysis to free memory
            # Important for preventing memory leaks with multiple requests
            import torch
            if torch.cuda.is_available():
                torch.cuda.empty_cache()
        
        # Optionally perform fact-checking if requested
        fact_check_results = None
        if request.include_fact_check:
            fact_checker = get_fact_checker()
            # Extract claims from analysis results
            claims = [claim['claim'] for claim in analysis_result.get('claims', [])]
            
            if claims:
                # Fact-check extracted claims (limit to 3 to avoid API rate limits)
                fact_check_results = await fact_checker.verify_claims(claims[:3])
            else:
                # If no claims extracted, fact-check the entire text
                # Truncate to reasonable length for API (200 chars)
                text_to_check = request.text[:200]
                if text_to_check.strip():
                    fact_check_results = await fact_checker.search_claim(text_to_check)
        
        # Combine all results into response
        response_data = {
            'text_analysis': analysis_result,
            'fact_check': fact_check_results,
            'input_length': len(request.text)
        }
        
        return AnalysisResponse(
            success=True,
            data=response_data,
            message="Text analysis completed successfully"
        )
        
    except HTTPException:
        # Re-raise HTTP exceptions (validation errors, etc.)
        raise
    except Exception as e:
        # Log unexpected errors and return 500
        logger.error(f"Error in text analysis: {e}")
        raise HTTPException(status_code=500, detail=f"Analysis error: {str(e)}")


@router.post("/analyze/image", response_model=AnalysisResponse)
async def analyze_image(
    file: UploadFile = File(..., description="Image file to analyze"),
    include_fact_check: bool = False
):
    """
    Analyze image content for manipulation and misinformation.
    
    This endpoint performs comprehensive image analysis including:
    - OCR text extraction (using TrOCR and Tesseract)
    - Image captioning for understanding (using BLIP)
    - Manipulation detection (basic heuristics)
    - Deepfake detection and reverse image search (if API key configured)
    - Optional fact-checking of extracted text
    
    The analysis uses multiple AI models:
    - TrOCR for optical character recognition
    - BLIP for image captioning
    - Google Vision API for reverse image search (if configured)
    
    Args:
        file: Uploaded image file (PNG, JPG, GIF, etc.)
            Maximum size is configured in settings (default 10MB)
        include_fact_check: Whether to fact-check text extracted from image
            Requires GOOGLE_FACT_CHECK_API_KEY to be configured
    
    Returns:
        AnalysisResponse containing:
            - success: Boolean indicating success
            - data: Dictionary with analysis results including:
                - image_analysis: Detailed image analysis results
                - fact_check: Fact-check results (if requested and text found)
                - file_name: Original filename
                - file_size: File size in bytes
            - message: Success message
    
    Raises:
        HTTPException 400: If file is not an image or exceeds size limit
        HTTPException 500: If analysis fails
    """
    try:
        # Validate file type - must be an image
        if not file.content_type or not file.content_type.startswith('image/'):
            raise HTTPException(status_code=400, detail="File must be an image")
        
        # Read image file into memory
        image_bytes = await file.read()
        
        # Check file size against configured maximum
        max_size = settings.max_image_size_mb * 1024 * 1024  # Convert MB to bytes
        if len(image_bytes) > max_size:
            raise HTTPException(
                status_code=400,
                detail=f"Image size exceeds maximum of {settings.max_image_size_mb}MB"
            )
        
        # Get or initialize image analyzer (lazy loading)
        analyzer = get_image_analyzer()
        try:
            # Perform comprehensive image analysis
            # include_verification=True enables deepfake detection and reverse search
            analysis_result = await analyzer.analyze(image_bytes, include_verification=True)
        finally:
            # Clear GPU cache after analysis to free memory
            # Image models are memory-intensive, so cleanup is important
            import torch
            if torch.cuda.is_available():
                torch.cuda.empty_cache()
        
        # Optionally fact-check extracted text if requested and text was found
        fact_check_results = None
        if include_fact_check and analysis_result.get('text_extraction', {}).get('has_text'):
            fact_checker = get_fact_checker()
            extracted_text = analysis_result['text_extraction']['extracted_text']
            # Limit text length for API (200 chars)
            fact_check_results = await fact_checker.search_claim(extracted_text[:200])
        
        # Combine all results into response
        response_data = {
            'image_analysis': analysis_result,
            'fact_check': fact_check_results,
            'file_name': file.filename,
            'file_size': len(image_bytes)
        }
        
        return AnalysisResponse(
            success=True,
            data=response_data,
            message="Image analysis completed successfully"
        )
        
    except HTTPException:
        # Re-raise HTTP exceptions (validation errors, etc.)
        raise
    except Exception as e:
        # Log unexpected errors and return 500
        logger.error(f"Error in image analysis: {e}")
        raise HTTPException(status_code=500, detail=f"Analysis error: {str(e)}")


@router.post("/fact-check")
async def fact_check_claim(query: str):
    """
    Fact-check a specific claim or statement.
    
    This endpoint searches the Google Fact Check Tools API database for
    fact-checked information about a given claim. It returns results from
    verified fact-checking organizations.
    
    Requires GOOGLE_FACT_CHECK_API_KEY to be configured in settings.
    Without the API key, returns an empty result with a note.
    
    Args:
        query: The claim or statement to fact-check (query parameter)
            Example: "The Earth is flat"
    
    Returns:
        AnalysisResponse containing:
            - success: Boolean indicating success
            - data: Dictionary with fact-check results including:
                - results: List of fact-checked claims matching the query
                - total_results: Number of results found
                - query: The original query string
            - message: Success message
    
    Raises:
        HTTPException 400: If query is empty
        HTTPException 500: If fact-check fails
    
    Note:
        This endpoint uses the Google Fact Check Tools API which requires
        an API key. See README.md for setup instructions.
    """
    try:
        # Validate query is not empty
        if not query or len(query.strip()) == 0:
            raise HTTPException(status_code=400, detail="Query cannot be empty")
        
        # Get or initialize fact checker (lazy loading)
        fact_checker = get_fact_checker()
        
        # Search for fact-checked information about the claim
        result = await fact_checker.search_claim(query)
        
        return AnalysisResponse(
            success=True,
            data=result,
            message="Fact-check completed"
        )
        
    except HTTPException:
        # Re-raise HTTP exceptions (validation errors, etc.)
        raise
    except Exception as e:
        # Log unexpected errors and return 500
        logger.error(f"Error in fact-check: {e}")
        raise HTTPException(status_code=500, detail=f"Fact-check error: {str(e)}")

