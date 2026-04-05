from fastapi import APIRouter
from typing import Dict, Any
import sqlite3

from app.config import config

router = APIRouter()

@router.get("/stats")
async def get_database_stats() -> Dict[str, Any]:
    """
    Get database statistics
    """
    conn = sqlite3.connect(config.DATABASE_PATH)
    cursor = conn.cursor()
    
    stats = {}
    
    # Count patients
    cursor.execute("SELECT COUNT(*) FROM patients")
    stats["total_patients"] = cursor.fetchone()[0]
    
    # Count doctors
    cursor.execute("SELECT COUNT(*) FROM doctors")
    stats["total_doctors"] = cursor.fetchone()[0]
    
    # Count appointments
    cursor.execute("SELECT COUNT(*) FROM appointments")
    stats["total_appointments"] = cursor.fetchone()[0]
    
    # Total revenue
    cursor.execute("SELECT SUM(total_amount) FROM invoices WHERE status = 'Paid'")
    revenue = cursor.fetchone()[0]
    stats["total_revenue"] = float(revenue) if revenue else 0
    
    # Pending invoices
    cursor.execute("SELECT COUNT(*) FROM invoices WHERE status = 'Pending'")
    stats["pending_invoices"] = cursor.fetchone()[0]
    
    # Unique cities
    cursor.execute("SELECT COUNT(DISTINCT city) FROM patients")
    stats["unique_cities"] = cursor.fetchone()[0]
    
    conn.close()
    
    return stats