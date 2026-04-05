

import unittest
import sqlite3
import os
import sys

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../backend')))

from app.config import config
from app.core.database.connection import db_connection
from app.core.database.queries import execute_safe_query, get_table_columns, get_all_tables


class TestDatabase(unittest.TestCase):
    """Test database functionality"""
    
    @classmethod
    def setUpClass(cls):
        """Set up test database connection"""
        cls.db_path = config.DATABASE_PATH
        cls.conn = sqlite3.connect(cls.db_path)
        cls.cursor = cls.conn.cursor()
    
    @classmethod
    def tearDownClass(cls):
        """Close database connection"""
        cls.conn.close()
    
    def test_database_connection(self):
        """Test database connection is successful"""
        self.assertIsNotNone(self.conn)
        result = self.cursor.execute("SELECT 1").fetchone()
        self.assertEqual(result[0], 1)
    
    def test_patients_table_exists(self):
        """Test patients table exists"""
        self.cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='patients'")
        result = self.cursor.fetchone()
        self.assertIsNotNone(result)
        self.assertEqual(result[0], 'patients')
    
    def test_doctors_table_exists(self):
        """Test doctors table exists"""
        self.cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='doctors'")
        result = self.cursor.fetchone()
        self.assertIsNotNone(result)
        self.assertEqual(result[0], 'doctors')
    
    def test_appointments_table_exists(self):
        """Test appointments table exists"""
        self.cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='appointments'")
        result = self.cursor.fetchone()
        self.assertIsNotNone(result)
        self.assertEqual(result[0], 'appointments')
    
    def test_treatments_table_exists(self):
        """Test treatments table exists"""
        self.cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='treatments'")
        result = self.cursor.fetchone()
        self.assertIsNotNone(result)
        self.assertEqual(result[0], 'treatments')
    
    def test_invoices_table_exists(self):
        """Test invoices table exists"""
        self.cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='invoices'")
        result = self.cursor.fetchone()
        self.assertIsNotNone(result)
        self.assertEqual(result[0], 'invoices')
    
    def test_patients_schema(self):
        """Test patients table has correct columns"""
        self.cursor.execute("PRAGMA table_info(patients)")
        columns = {row[1]: row[2] for row in self.cursor.fetchall()}
        
        expected_columns = {
            'id': 'INTEGER',
            'first_name': 'TEXT',
            'last_name': 'TEXT',
            'email': 'TEXT',
            'phone': 'TEXT',
            'date_of_birth': 'DATE',
            'gender': 'TEXT',
            'city': 'TEXT',
            'registered_date': 'DATE'
        }
        
        for col, col_type in expected_columns.items():
            self.assertIn(col, columns)
            self.assertEqual(columns[col], col_type)
    
    def test_doctors_schema(self):
        """Test doctors table has correct columns"""
        self.cursor.execute("PRAGMA table_info(doctors)")
        columns = {row[1]: row[2] for row in self.cursor.fetchall()}
        
        expected_columns = {
            'id': 'INTEGER',
            'name': 'TEXT',
            'specialization': 'TEXT',
            'department': 'TEXT',
            'phone': 'TEXT'
        }
        
        for col, col_type in expected_columns.items():
            self.assertIn(col, columns)
            self.assertEqual(columns[col], col_type)
    
    def test_patients_data_count(self):
        """Test patients table has at least 200 records"""
        self.cursor.execute("SELECT COUNT(*) FROM patients")
        count = self.cursor.fetchone()[0]
        self.assertGreaterEqual(count, 200)
    
    def test_doctors_data_count(self):
        """Test doctors table has exactly 15 records"""
        self.cursor.execute("SELECT COUNT(*) FROM doctors")
        count = self.cursor.fetchone()[0]
        self.assertEqual(count, 15)
    
    def test_appointments_data_count(self):
        """Test appointments table has at least 500 records"""
        self.cursor.execute("SELECT COUNT(*) FROM appointments")
        count = self.cursor.fetchone()[0]
        self.assertGreaterEqual(count, 500)
    
    def test_treatments_data_count(self):
        """Test treatments table has at least 350 records"""
        self.cursor.execute("SELECT COUNT(*) FROM treatments")
        count = self.cursor.fetchone()[0]
        self.assertGreaterEqual(count, 350)
    
    def test_invoices_data_count(self):
        """Test invoices table has at least 300 records"""
        self.cursor.execute("SELECT COUNT(*) FROM invoices")
        count = self.cursor.fetchone()[0]
        self.assertGreaterEqual(count, 300)
    
    def test_foreign_key_patients_appointments(self):
        """Test foreign key relationship between patients and appointments"""
        self.cursor.execute("""
            SELECT COUNT(*) FROM appointments a 
            LEFT JOIN patients p ON a.patient_id = p.id 
            WHERE p.id IS NULL
        """)
        orphan_count = self.cursor.fetchone()[0]
        self.assertEqual(orphan_count, 0)
    
    def test_foreign_key_doctors_appointments(self):
        """Test foreign key relationship between doctors and appointments"""
        self.cursor.execute("""
            SELECT COUNT(*) FROM appointments a 
            LEFT JOIN doctors d ON a.doctor_id = d.id 
            WHERE d.id IS NULL
        """)
        orphan_count = self.cursor.fetchone()[0]
        self.assertEqual(orphan_count, 0)
    
    def test_foreign_key_appointments_treatments(self):
        """Test foreign key relationship between appointments and treatments"""
        self.cursor.execute("""
            SELECT COUNT(*) FROM treatments t 
            LEFT JOIN appointments a ON t.appointment_id = a.id 
            WHERE a.id IS NULL
        """)
        orphan_count = self.cursor.fetchone()[0]
        self.assertEqual(orphan_count, 0)
    
    def test_foreign_key_patients_invoices(self):
        """Test foreign key relationship between patients and invoices"""
        self.cursor.execute("""
            SELECT COUNT(*) FROM invoices i 
            LEFT JOIN patients p ON i.patient_id = p.id 
            WHERE p.id IS NULL
        """)
        orphan_count = self.cursor.fetchone()[0]
        self.assertEqual(orphan_count, 0)
    
    def test_gender_values_valid(self):
        """Test gender column only has M or F values"""
        self.cursor.execute("SELECT DISTINCT gender FROM patients WHERE gender IS NOT NULL")
        genders = [row[0] for row in self.cursor.fetchall()]
        for gender in genders:
            self.assertIn(gender, ['M', 'F'])
    
    def test_appointment_status_valid(self):
        """Test appointment status only has valid values"""
        valid_statuses = ['Scheduled', 'Completed', 'Cancelled', 'No-Show']
        self.cursor.execute("SELECT DISTINCT status FROM appointments")
        statuses = [row[0] for row in self.cursor.fetchall()]
        for status in statuses:
            self.assertIn(status, valid_statuses)
    
    def test_invoice_status_valid(self):
        """Test invoice status only has valid values"""
        valid_statuses = ['Paid', 'Pending', 'Overdue']
        self.cursor.execute("SELECT DISTINCT status FROM invoices")
        statuses = [row[0] for row in self.cursor.fetchall()]
        for status in statuses:
            self.assertIn(status, valid_statuses)
    
    def test_cost_non_negative(self):
        """Test treatment costs are non-negative"""
        self.cursor.execute("SELECT MIN(cost) FROM treatments")
        min_cost = self.cursor.fetchone()[0]
        self.assertGreaterEqual(min_cost, 0)
    
    def test_total_amount_non_negative(self):
        """Test invoice total amounts are non-negative"""
        self.cursor.execute("SELECT MIN(total_amount) FROM invoices")
        min_amount = self.cursor.fetchone()[0]
        self.assertGreaterEqual(min_amount, 0)
    
    def test_paid_amount_not_exceeds_total(self):
        """Test paid amount does not exceed total amount"""
        self.cursor.execute("""
            SELECT COUNT(*) FROM invoices 
            WHERE paid_amount > total_amount
        """)
        invalid_count = self.cursor.fetchone()[0]
        self.assertEqual(invalid_count, 0)
    
    def test_get_all_tables(self):
        """Test get_all_tables function returns correct tables"""
        tables = get_all_tables()
        expected_tables = ['patients', 'doctors', 'appointments', 'treatments', 'invoices']
        for table in expected_tables:
            self.assertIn(table, tables)
    
    def test_get_table_columns(self):
        """Test get_table_columns returns correct columns"""
        columns = get_table_columns('patients')
        expected_columns = ['id', 'first_name', 'last_name', 'email', 'phone', 
                           'date_of_birth', 'gender', 'city', 'registered_date']
        for col in expected_columns:
            self.assertIn(col, columns)


if __name__ == '__main__':
    unittest.main()