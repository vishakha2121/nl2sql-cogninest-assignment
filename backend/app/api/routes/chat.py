from fastapi import APIRouter, HTTPException
from typing import Dict, Any

from app.api.models.request_models import ChatRequest
from app.api.models.response_models import ChatResponse
from app.utils.logger import logger

# Try to import Vanna, fallback to simple service
try:
    from app.services.chat_service import ChatService
    chat_service = ChatService()
    logger.info("Using Vanna AI service")
except Exception as e:
    from app.services.simple_chat_service import SimpleChatService
    chat_service = SimpleChatService()
    logger.info(f"Using Simple service (Vanna not available: {e})")

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest) -> Dict[str, Any]:
    try:
        logger.info(f"Received question: {request.question}")
        result = chat_service.process_question(request.question)
        logger.info(f"Successfully processed question")
        return result
    except Exception as e:
        logger.error(f"Error processing question: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))