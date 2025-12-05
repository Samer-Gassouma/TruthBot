"""
Configuration settings for TruthBot backend.

This module defines all configuration settings for the TruthBot application.
Settings are loaded from environment variables or a .env file using Pydantic
settings management.

All settings can be overridden by setting environment variables with the
same name (case-insensitive).

Example:
    To set the API key, create a .env file with:
    GOOGLE_FACT_CHECK_API_KEY=your_key_here
    GOOGLE_AI_API_KEY=your_key_here
"""
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.
    
    This class uses Pydantic BaseSettings to automatically load configuration
    from environment variables or a .env file. All fields can be overridden
    by setting the corresponding environment variable.
    
    Attributes:
        google_fact_check_api_key: Optional API key for Google Fact Check Tools API.
            Required for fact-checking features. Get from Google Cloud Console.
        google_ai_api_key: Optional API key for Google AI services (Vision API, Gemini).
            Required for reverse image search and advanced image analysis.
        host: Server host address. Default "0.0.0.0" listens on all interfaces.
        port: Server port number. Default 8000.
        debug: Enable debug mode. Provides verbose logging and auto-reload.
        use_gpu: Enable GPU acceleration for AI models. Requires CUDA-capable GPU.
        max_text_length: Maximum length of text input in characters. Default 1000.
        max_image_size_mb: Maximum image file size in megabytes. Default 10MB.
        google_fact_check_url: Base URL for Google Fact Check Tools API.
    """
    
    # API Keys
    google_fact_check_api_key: Optional[str] = None
    """
    Google Fact Check Tools API key.
    
    Required for fact-checking features. Get your API key from:
    https://console.cloud.google.com/
    
    Enable "Fact Check Tools API" in your Google Cloud project.
    """
    
    google_ai_api_key: Optional[str] = None
    """
    Google AI API key for Vision API and Gemini.
    
    Required for reverse image search and advanced image analysis features.
    Get your API key from Google Cloud Console after enabling:
    - Cloud Vision API
    - Generative Language API (for Gemini)
    """
    
    # Server Configuration
    host: str = "0.0.0.0"
    """
    Server host address.
    
    "0.0.0.0" listens on all network interfaces, allowing external connections.
    Use "127.0.0.1" or "localhost" to restrict to localhost only.
    """
    
    port: int = 8000
    """
    Server port number.
    
    Default is 8000. Change if port is already in use.
    Ensure the port is not blocked by firewall rules.
    """
    
    debug: bool = True
    """
    Enable debug mode.
    
    When True:
    - Provides verbose logging (INFO level)
    - Enables auto-reload on code changes
    - Shows detailed error messages
    
    Set to False in production for better performance and security.
    """
    
    # Model Configuration
    use_gpu: bool = True
    """
    Enable GPU acceleration for AI models.
    
    When True, models will use CUDA if available for faster inference.
    Falls back to CPU automatically if GPU is not available.
    Requires PyTorch with CUDA support installed.
    """
    
    max_text_length: int = 1000
    """
    Maximum length of text input in characters.
    
    Text longer than this will be truncated before analysis.
    Increase for longer documents, but be aware of model limitations
    and processing time.
    """
    
    max_image_size_mb: int = 10
    """
    Maximum image file size in megabytes.
    
    Images larger than this will be rejected to prevent memory issues.
    Adjust based on available system memory and model requirements.
    """
    
    # API URLs
    google_fact_check_url: str = "https://factchecktools.googleapis.com/v1alpha1/claims:search"
    """
    Base URL for Google Fact Check Tools API.
    
    Typically doesn't need to be changed unless using a different endpoint
    or API version.
    """
    
    class Config:
        """
        Pydantic configuration for settings.
        
        env_file: Load settings from .env file in project root.
        case_sensitive: Environment variable names are case-insensitive.
        """
        env_file = ".env"  # Load from .env file
        case_sensitive = False  # Allow case-insensitive env var names


# Global settings instance
# Import this in other modules to access configuration
settings = Settings()

