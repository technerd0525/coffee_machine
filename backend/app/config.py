"""Configuration management for the application"""
import os
from typing import List


class Settings:
    """Application settings"""
    
    # API Settings
    API_TITLE: str = os.getenv("API_TITLE", "Coffee Machine API")
    API_VERSION: str = os.getenv("API_VERSION", "1.0.0")
    API_DESCRIPTION: str = os.getenv("API_DESCRIPTION", "API for managing a coffee machine")
    
    # Server Settings
    HOST: str = os.getenv("HOST", "0.0.0.0")
    PORT: int = int(os.getenv("PORT", "8000"))
    
    # CORS Settings
    CORS_ORIGINS: List[str] = os.getenv(
        "CORS_ORIGINS",
        "http://localhost:5173,http://localhost:3000,http://localhost:8080"
    ).split(",")
    
    # Storage Settings
    STORAGE_TYPE: str = os.getenv("STORAGE_TYPE", "file")
    STATE_FILE_PATH: str = os.getenv("STATE_FILE_PATH", "coffee_machine_state.json")
    
    # Coffee Machine Defaults
    DEFAULT_WATER_CAPACITY_ML: float = float(os.getenv("DEFAULT_WATER_CAPACITY_ML", "2000.0"))
    DEFAULT_COFFEE_CAPACITY_G: float = float(os.getenv("DEFAULT_COFFEE_CAPACITY_G", "500.0"))


settings = Settings()

