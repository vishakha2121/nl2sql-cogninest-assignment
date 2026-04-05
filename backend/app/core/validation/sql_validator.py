import re

DANGEROUS_KEYWORDS = [
    "INSERT", "UPDATE", "DELETE", "DROP", "ALTER", "CREATE",
    "EXEC", "EXECUTE", "xp_", "sp_", "GRANT", "REVOKE",
    "SHUTDOWN", "TRUNCATE", "MERGE", "REPLACE"
]

SYSTEM_TABLES = [
    "sqlite_master", "sqlite_sequence", "sqlite_temp_master"
]

def validate_sql_query(sql_query: str) -> tuple:
    """
    Validate SQL query is safe to execute
    Returns: (is_valid, error_message)
    """
    
    if not sql_query:
        return False, "Empty SQL query"
    
    sql_upper = sql_query.strip().upper()
    
    # Check if query starts with SELECT
    if not sql_upper.startswith("SELECT"):
        return False, "Only SELECT queries are allowed"
    
    # Check for dangerous keywords
    for keyword in DANGEROUS_KEYWORDS:
        pattern = r'\b' + re.escape(keyword) + r'\b'
        if re.search(pattern, sql_upper):
            return False, f"Dangerous keyword '{keyword}' not allowed"
    
    # Check for system tables
    for table in SYSTEM_TABLES:
        if table.lower() in sql_query.lower():
            return False, f"Access to system table '{table}' not allowed"
    
    # Check for multiple statements (SQL injection)
    if ";" in sql_query and not sql_query.strip().endswith(";"):
        statements = sql_query.strip().split(";")
        if len(statements) > 1 and statements[-1].strip():
            return False, "Multiple SQL statements not allowed"
    
    return True, None