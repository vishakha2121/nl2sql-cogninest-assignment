import re
from typing import List, Dict, Any

def clean_sql_query(sql: str) -> str:
    """Clean and format SQL query"""
    # Remove comments
    sql = re.sub(r'--.*$', '', sql, flags=re.MULTILINE)
    sql = re.sub(r'/\*.*?\*/', '', sql, flags=re.DOTALL)
    
    # Normalize whitespace
    sql = ' '.join(sql.split())
    
    return sql.strip()

def format_results_as_markdown(results: List[Dict[str, Any]], limit: int = 10) -> str:
    """Format results as markdown table"""
    if not results:
        return "No results found."
    
    headers = list(results[0].keys())
    rows = results[:limit]
    
    # Create markdown table
    header_row = "| " + " | ".join(headers) + " |"
    separator_row = "|" + "|".join(["---" for _ in headers]) + "|"
    data_rows = []
    
    for row in rows:
        values = [str(row.get(h, "")) for h in headers]
        data_rows.append("| " + " | ".join(values) + " |")
    
    table = "\n".join([header_row, separator_row] + data_rows)
    
    if len(results) > limit:
        table += f"\n\n*Showing {limit} of {len(results)} results*"
    
    return table

def truncate_string(s: str, max_length: int = 100) -> str:
    """Truncate string to max length"""
    if len(s) <= max_length:
        return s
    return s[:max_length - 3] + "..."

def generate_session_id() -> str:
    """Generate a unique session ID"""
    import uuid
    return str(uuid.uuid4())