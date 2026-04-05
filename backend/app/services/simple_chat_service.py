import sqlite3
import re
import os
from app.config import config

class SimpleChatService:
    def __init__(self):
        self.db_path = config.DATABASE_PATH
        print(f"Database path: {self.db_path}")
        
    def check_tables(self):
        """Check if tables exist"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = cursor.fetchall()
        conn.close()
        return [t[0] for t in tables]
    
    def process_question(self, question: str):
        """Process question and return SQL result"""
        
        # First, check what tables exist
        tables = self.check_tables()
        print(f"Available tables: {tables}")
        
        question_lower = question.lower()
        
        # Define SQL queries for different questions
        queries = {
            "how many patients": "SELECT COUNT(*) as total_patients FROM patients",
            "count patients": "SELECT COUNT(*) as total_patients FROM patients",
            "total patients": "SELECT COUNT(*) as total_patients FROM patients",
            "list all doctors": "SELECT id, name, specialization, department FROM doctors",
            "all doctors": "SELECT id, name, specialization, department FROM doctors",
            "show doctors": "SELECT id, name, specialization FROM doctors",
            "total revenue": "SELECT SUM(total_amount) as total_revenue FROM invoices WHERE status = 'Paid'",
            "revenue": "SELECT SUM(total_amount) as total_revenue FROM invoices WHERE status = 'Paid'",
            "revenue by doctor": """SELECT d.name, COALESCE(SUM(i.total_amount), 0) as total_revenue 
                     FROM doctors d
                     LEFT JOIN appointments a ON d.id = a.doctor_id 
                     LEFT JOIN invoices i ON a.patient_id = i.patient_id AND i.status = 'Paid'
                     GROUP BY d.id, d.name 
                     ORDER BY total_revenue DESC""",
            "doctor appointments": """SELECT d.name, COUNT(a.id) as appointment_count 
                     FROM doctors d
                     LEFT JOIN appointments a ON d.id = a.doctor_id 
                     GROUP BY d.id, d.name 
                     ORDER BY appointment_count DESC""",
            "most appointments": """SELECT d.name, COUNT(a.id) as appointment_count 
                     FROM doctors d
                     JOIN appointments a ON d.id = a.doctor_id 
                     GROUP BY d.id, d.name 
                     ORDER BY appointment_count DESC LIMIT 1""",
            "busiest doctor": """SELECT d.name, COUNT(a.id) as appointment_count 
                     FROM doctors d
                     JOIN appointments a ON d.id = a.doctor_id 
                     GROUP BY d.id, d.name 
                     ORDER BY appointment_count DESC LIMIT 1""",
            "top patients": """SELECT p.first_name, p.last_name, COALESCE(SUM(i.total_amount), 0) as total_spending 
                     FROM patients p
                     LEFT JOIN invoices i ON p.id = i.patient_id AND i.status = 'Paid'
                     GROUP BY p.id, p.first_name, p.last_name 
                     ORDER BY total_spending DESC LIMIT 5""",
            "unpaid invoices": """SELECT p.first_name, p.last_name, i.total_amount, i.invoice_date, i.status
                     FROM invoices i
                     JOIN patients p ON i.patient_id = p.id
                     WHERE i.status IN ('Pending', 'Overdue')""",
            "appointments last month": """SELECT COUNT(*) as appointment_count 
                     FROM appointments 
                     WHERE strftime('%Y-%m', appointment_date) = strftime('%Y-%m', date('now', '-1 month'))""",
            "cancelled appointments": """SELECT COUNT(*) as cancelled_count 
                     FROM appointments 
                     WHERE status = 'Cancelled'""",
        }
        
        # Find matching query
        sql = None
        for key, query in queries.items():
            if key in question_lower:
                sql = query
                break
        
        # Default query if no match found
        if sql is None:
            sql = "SELECT COUNT(*) as total_records FROM patients"
        
        print(f"Executing SQL: {sql}")
        
        # Execute SQL
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute(sql)
            rows = cursor.fetchall()
            
            # Get column names
            columns = [description[0] for description in cursor.description] if cursor.description else []
            
            # Convert rows to list of lists
            data = [list(row) for row in rows]
            
            conn.close()
            
            # Generate message
            if "COUNT" in sql.upper():
                if data and data[0]:
                    count = data[0][0]
                    message = f"Found {count} records matching your query."
                else:
                    message = "Query executed successfully."
            elif "SUM" in sql.upper():
                if data and data[0] and data[0][0]:
                    amount = data[0][0]
                    message = f"Total amount: ₹{amount:,.2f}"
                else:
                    message = "No revenue data found."
            else:
                message = f"Found {len(data)} results."
            
            return {
                "message": message,
                "sql_query": sql,
                "columns": columns,
                "rows": data,
                "row_count": len(data),
                "success": True,
                "error": None
            }
            
        except Exception as e:
            print(f"Database error: {str(e)}")
            return {
                "message": f"Database error: {str(e)}",
                "sql_query": sql,
                "columns": [],
                "rows": [],
                "row_count": 0,
                "success": False,
                "error": str(e)
            }