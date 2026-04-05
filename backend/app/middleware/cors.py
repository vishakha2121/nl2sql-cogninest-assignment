from fastapi.middleware.cors import CORSMiddleware

from app.config import config

def setup_cors(app):
    """Configure CORS for the application"""
    app.add_middleware(
        CORSMiddleware,
        allow_origins=config.ALLOWED_ORIGINS,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )