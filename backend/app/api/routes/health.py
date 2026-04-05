from fastapi import APIRouter
from typing import Dict, Any
import sqlite3

from app.config import config
from app.core.vanna_agent.agent_config import get_agent

router = APIRouter()

@router.get("/health")
async def health_check() -> Dict[str, Any]:
    """
    Check system health status
    """
    db_status = "disconnected"
    try:
        conn = sqlite3.connect(config.DATABASE_PATH)
        conn.execute("SELECT 1")
        conn.close()
        db_status = "connected"
    except Exception as e:
        db_status = f"error: {str(e)}"
    
    agent = get_agent()
    memory_count = len(agent.memory.get_all_memories()) if agent else 0
    
    return {
        "status": "ok",
        "database": db_status,
        "agent_memory_items": memory_count,
        "llm_provider": "Google Gemini",
        "vanna_version": "2.0"
    }