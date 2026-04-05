from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.config import config
from app.api.routes import chat, health, history, stats, suggestions
from app.middleware.rate_limiter import RateLimitMiddleware
from app.middleware.request_logger import RequestLoggerMiddleware
from app.utils.logger import logger

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    logger.info("Starting NL2SQL Application...")
    logger.info(f"Database Path: {config.DATABASE_PATH}")
    logger.info(f"LLM Model: {config.LLM_MODEL}")
    yield
    # Shutdown
    logger.info("Shutting down NL2SQL Application...")

app = FastAPI(
    title="NL2SQL AI Assistant",
    description="Natural Language to SQL using Vanna AI 2.0 and Gemini",
    version="1.0.0",
    lifespan=lifespan
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=config.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Custom Middleware
app.add_middleware(RateLimitMiddleware)
app.add_middleware(RequestLoggerMiddleware)

# Include Routers
app.include_router(health.router, tags=["Health"])
app.include_router(chat.router, prefix="/api/v1", tags=["Chat"])
app.include_router(history.router, prefix="/api/v1", tags=["History"])
app.include_router(stats.router, prefix="/api/v1", tags=["Statistics"])
app.include_router(suggestions.router, prefix="/api/v1", tags=["Suggestions"])

@app.get("/")
async def root():
    return {
        "message": "NL2SQL AI Assistant API",
        "version": "1.0.0",
        "status": "running",
        "endpoints": [
            "/health",
            "/api/v1/chat",
            "/api/v1/history",
            "/api/v1/stats",
            "/api/v1/suggestions",
            "/docs"
        ]
    }