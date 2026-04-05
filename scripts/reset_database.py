
import os
import sys
import shutil
import sqlite3

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../backend')))

from app.core.database.setup_database import setup_database
from app.config import config


def reset_database():
    """Reset database by deleting and recreating"""
    
    print("🔄 Resetting Database...")
    print("=" * 40)
    
    db_path = config.DATABASE_PATH
    
    # Check if database exists
    if os.path.exists(db_path):
        print(f"📁 Found existing database at: {db_path}")
        
        # Create backup before reset
        backup_path = f"{db_path}.backup"
        print(f"💾 Creating backup at: {backup_path}")
        shutil.copy2(db_path, backup_path)
        
        # Delete existing database files
        print(f"🗑️  Deleting old database...")
        os.remove(db_path)
        
        # Also remove WAL files if they exist
        wal_path = f"{db_path}-wal"
        shm_path = f"{db_path}-shm"
        
        if os.path.exists(wal_path):
            os.remove(wal_path)
        if os.path.exists(shm_path):
            os.remove(shm_path)
            
        print("✅ Old database removed")
    
    # Create new database
    print("🏗️  Creating fresh database...")
    setup_database()
    
    print("")
    print("✅ Database reset complete!")
    print("=" * 40)
    
    # Verify database
    verify_database(db_path)


def verify_database(db_path):
    """Verify database was created correctly"""
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    tables = ['patients', 'doctors', 'appointments', 'treatments', 'invoices']
    
    print("\n📊 Database Verification:")
    print("-" * 30)
    
    for table in tables:
        cursor.execute(f"SELECT COUNT(*) FROM {table}")
        count = cursor.fetchone()[0]
        print(f"  {table}: {count} records")
    
    conn.close()
    
    print("")
    print("✅ Database is ready to use!")


def interactive_reset():
    """Interactive reset with confirmation"""
    
    print("⚠️  WARNING: This will DELETE all database data! ⚠️")
    print("=" * 50)
    print("")
    
    # Check if database exists
    db_path = config.DATABASE_PATH
    if os.path.exists(db_path):
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Get record counts
        cursor.execute("SELECT COUNT(*) FROM patients")
        patients = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM appointments")
        appointments = cursor.fetchone()[0]
        
        conn.close()
        
        print(f"Current database has:")
        print(f"  - {patients} patients")
        print(f"  - {appointments} appointments")
        print("")
    
    # Ask for confirmation
    response = input("Are you sure you want to reset the database? (yes/no): ")
    
    if response.lower() == 'yes':
        reset_database()
    else:
        print("❌ Reset cancelled.")
        sys.exit(0)


if __name__ == "__main__":
    # Check if running with --force flag
    if len(sys.argv) > 1 and sys.argv[1] == '--force':
        reset_database()
    else:
        interactive_reset()