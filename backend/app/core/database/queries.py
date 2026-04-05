from typing import List, Dict, Any
from app.core.database.connection import db_connection

def execute_safe_query(sql_query: str) -> List[Dict[str, Any]]:
    """Execute a validated SQL query and return results"""
    try:
        results = db_connection.execute_query(sql_query)
        return results
    except Exception as e:
        raise Exception(f"Query execution failed: {str(e)}")

def get_table_columns(table_name: str) -> List[str]:
    """Get column names for a table"""
    query = f"PRAGMA table_info({table_name})"
    results = db_connection.execute_query(query)
    return [row['name'] for row in results]

def get_all_tables() -> List[str]:
    """Get all table names in database"""
    query = "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'"
    results = db_connection.execute_query(query)
    return [row['name'] for row in results]