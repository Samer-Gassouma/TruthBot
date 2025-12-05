"""
Main FastAPI application for TruthBot.

This module initializes and configures the FastAPI application for the TruthBot
misinformation detection system. It sets up CORS, logging, and includes all
API routes for text and image analysis.

The application provides endpoints for:
- Text analysis and misinformation detection
- Image analysis and manipulation detection
- Fact-checking integration with external APIs
- Health checks and system status

Author: TruthBot Development Team
Version: 1.0.0
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import logging
import uvicorn

from backend.api.routes import router
from backend.config import settings

# Configure logging
# Set log level based on debug mode from settings
# INFO level provides detailed information during development
# WARNING level reduces noise in production
logging.basicConfig(
    level=logging.INFO if settings.debug else logging.WARNING,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

# Create FastAPI app instance
# This is the main application object that handles all HTTP requests
app = FastAPI(
    title="TruthBot API",
    description="AI-powered misinformation detection system",
    version="1.0.0",
    docs_url="/docs",  # Swagger UI documentation endpoint
    redoc_url="/redoc"  # ReDoc documentation endpoint
)

# Configure CORS (Cross-Origin Resource Sharing)
# Allows frontend applications from different origins to access the API
# WARNING: In production, replace "*" with specific allowed origins for security
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify actual origins (e.g., ["https://yourdomain.com"])
    allow_credentials=True,  # Allow cookies and authentication headers
    allow_methods=["*"],  # Allow all HTTP methods (GET, POST, etc.)
    allow_headers=["*"],  # Allow all request headers
)

# Include API routers
# All routes defined in backend.api.routes will be accessible under /api prefix
app.include_router(router, prefix="/api", tags=["analysis"])


@app.on_event("startup")
async def startup_event():
    """
    Initialize application on startup.
    
    This function is called when the FastAPI application starts. It:
    - Logs startup information
    - Checks GPU availability for AI model inference
    - Configures device settings based on available hardware
    
    GPU detection helps optimize model performance. If GPU is available
    and enabled in settings, models will use CUDA for faster inference.
    """
    logger.info("TruthBot API starting up...")
    logger.info(f"Debug mode: {settings.debug}")
    
    # Check GPU availability for AI model inference
    # PyTorch models can use GPU (CUDA) for significantly faster processing
    import torch
    cuda_available = torch.cuda.is_available()
    
    if settings.use_gpu:
        if cuda_available:
            # GPU is available and enabled - log device information
            logger.info(f"✅ GPU enabled: {torch.cuda.get_device_name(0)}")
            logger.info(f"✅ CUDA device count: {torch.cuda.device_count()}")
        else:
            # GPU requested but not available - fallback to CPU
            logger.warning("⚠️ GPU enabled in config but CUDA not available, will use CPU")
    else:
        # GPU explicitly disabled in configuration
        logger.info("GPU disabled in configuration")


@app.on_event("shutdown")
async def shutdown_event():
    """
    Cleanup resources on application shutdown.
    
    This function is called when the FastAPI application shuts down. It:
    - Logs shutdown information
    - Closes HTTP clients to prevent resource leaks
    - Performs any necessary cleanup operations
    """
    logger.info("TruthBot API shutting down...")
    
    # Close fact checker HTTP client to prevent resource leaks
    # The fact checker uses an async HTTP client that should be properly closed
    from backend.api.routes import fact_checker
    if fact_checker:
        await fact_checker.close()


if __name__ == "__main__":
    """
    Entry point for running the application directly.
    
    This allows running the server with: python -m backend.main
    or: python backend/main.py
    
    The server will:
    - Listen on the host and port specified in settings
    - Enable auto-reload in debug mode (restarts on code changes)
    - Set appropriate log levels based on debug mode
    """
    uvicorn.run(
        "backend.main:app",  # Application module path
        host=settings.host,  # Server host (default: 0.0.0.0 for all interfaces)
        port=settings.port,  # Server port (default: 8000)
        reload=settings.debug,  # Auto-reload on code changes (development only)
        log_level="info" if settings.debug else "warning"  # Verbose logging in debug mode
    )

