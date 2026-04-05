from fastapi import APIRouter, Query
from typing import List, Dict, Any

router = APIRouter()

# In-memory history (in production, use database)
query_history = []

@router.get("/history")
async def get_history(
    limit: int = Query(50, ge=1, le=100),
    offset: int = Query(0, ge=0)
) -> Dict[str, Any]:
    """
    Get query history
    """
    start = offset
    end = offset + limit
    
    return {
        "total": len(query_history),
        "limit": limit,
        "offset": offset,
        "queries": query_history[start:end]
    }

@router.post("/history/save")
async def save_to_history(question: str, sql: str, success: bool):
    """
    Save query to history (internal use)
    """
    query_history.insert(0, {
        "question": question,
        "sql": sql,
        "success": success,
        "timestamp": None  # Will be added in actual implementation
    })
    
    # Keep only last 1000 queries
    while len(query_history) > 1000:
        query_history.pop()
    
    return {"status": "saved"}