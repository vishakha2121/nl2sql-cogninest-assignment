def _extract_sql_from_response(self, response) -> str:
    """Extract SQL from Vanna agent response"""
    # Convert response to string and look for SQL
    content = str(response)
    
    # Look for SQL patterns
    import re
    sql_pattern = r'SELECT\s+.*?(?:;|$)' 
    match = re.search(sql_pattern, content, re.IGNORECASE | re.DOTALL)
    
    if match:
        return match.group(0).strip()
    
    return None