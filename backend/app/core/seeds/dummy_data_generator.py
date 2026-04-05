import random
from datetime import datetime, timedelta
import sqlite3

def generate_dummy_data():
    """Generate complete dummy data for the database"""
    
    conn = sqlite3.connect("clinic.db")
    cursor = conn.cursor()
    
    # This function is now integrated into setup_database.py
    # Keeping this as a reference module
    
    conn.close()
    print("Dummy data generator module loaded")

if __name__ == "__main__":
    generate_dummy_data()