from typing import List, Dict, Any
from app.core.database.connection import db_connection
from app.utils.logger import logger

class QueryService:
    def __init__(self):
        self.connection = db_connection
    
    def execute_query(self, sql: str) -> List[Dict[str, Any]]:
        """Execute a query and return results"""
        try:
            return self.connection.execute_query(sql)
        except Exception as e:
            logger.error(f"Query execution error: {str(e)}")
            raise
    
    def get_table_preview(self, table_name: str, limit: int = 10) -> List[Dict[str, Any]]:
        """Get preview of table data"""
        sql = f"SELECT * FROM {table_name} LIMIT {limit}"
        return self.execute_query(sql)
    
    def get_table_schema(self, table_name: str) -> List[Dict[str, Any]]:
        """Get schema information for a table"""
        sql = f"PRAGMA table_info({table_name})"
        return self.execute_query(sql)

query_service = QueryService()