from pydantic import BaseModel
from typing import List, Optional, Dict, Any

class ChatResponse(BaseModel):
    message: str
    sql_query: Optional[str] = None
    columns: Optional[List[str]] = None
    rows: Optional[List[List[Any]]] = None
    row_count: int = 0
    chart: Optional[Dict[str, Any]] = None
    chart_type: Optional[str] = None
    success: bool = True
    error: Optional[str] = None

class HealthResponse(BaseModel):
    status: str
    database: str
    agent_memory_items: int
    llm_provider: str
    vanna_version: str