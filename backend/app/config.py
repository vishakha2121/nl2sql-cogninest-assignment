import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # API Keys
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    
    # Database
    DATABASE_PATH = os.getenv("DATABASE_PATH", "./app/core/database/clinic.db")
    
    # Server
    BACKEND_PORT = int(os.getenv("BACKEND_PORT", 8000))
    BACKEND_HOST = os.getenv("BACKEND_HOST", "0.0.0.0")
    
    # CORS
    ALLOWED_ORIGINS = os.getenv("ALLOWED_ORIGINS", "http://localhost:3000").split(",")
    
    # Cache
    CACHE_TTL = int(os.getenv("CACHE_TTL", 3600))
    
    # Logging
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    
    # LLM Configuration
    LLM_MODEL = "gemini-2.0-flash-exp"
    LLM_TEMPERATURE = 0.1
    LLM_MAX_TOKENS = 2000

config = Config()