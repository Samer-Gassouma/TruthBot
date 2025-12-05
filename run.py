#!/usr/bin/env python3
"""
Simple script to run the TruthBot backend server.

This script provides a convenient way to start the TruthBot API server.
It configures PyTorch CUDA memory allocation to reduce fragmentation and
starts the FastAPI application using uvicorn.

Usage:
    python run.py
    
    Or make it executable:
    chmod +x run.py
    ./run.py

The server will start on the host and port specified in settings (default: 0.0.0.0:8000).
Configuration can be overridden via environment variables or .env file.
"""
import os
import uvicorn
from backend.config import settings

# Set PyTorch CUDA memory allocation config to reduce fragmentation
# This helps prevent GPU memory fragmentation issues when loading multiple models
# expandable_segments allows PyTorch to allocate memory more efficiently
os.environ['PYTORCH_CUDA_ALLOC_CONF'] = 'expandable_segments:True'

if __name__ == "__main__":
    """
    Entry point for running the server.
    
    Starts the FastAPI application using uvicorn with settings from config.
    The server will:
    - Listen on the configured host and port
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

