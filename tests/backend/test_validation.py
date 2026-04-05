

import unittest
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../backend')))

from app.core.validation.sql_validator import validate_sql_query


class TestSQLValidation(unittest.TestCase):
    """Test SQL validation functionality"""
    
    def test_valid_select_query(self):
        """Test valid SELECT query passes validation"""
        sql = "SELECT * FROM patients"
        is_valid, error = validate_sql_query(sql)
        self.assertTrue(is_valid)
        self.assertIsNone(error)
    
    def test_valid_select_with_where(self):
        """Test SELECT with WHERE clause passes validation"""
        sql = "SELECT id, name FROM doctors WHERE specialization = 'Cardiology'"
        is_valid, error = validate_sql_query(sql)
        self.assertTrue(is_valid)
        self.assertIsNone(error)
    
    def test_valid_select_with_join(self):
        """Test SELECT with JOIN passes validation"""
        sql = """
            SELECT p.first_name, p.last_name, a.appointment_date 
            FROM patients p 
            JOIN appointments a ON p.id = a.patient_id
        """
        is_valid, error = validate_sql_query(sql)
        self.assertTrue(is_valid)
        self.assertIsNone(error)
    
    def test_valid_select_with_group_by(self):
        """Test SELECT with GROUP BY passes validation"""
        sql = "SELECT city, COUNT(*) FROM patients GROUP BY city"
        is_valid, error = validate_sql_query(sql)
        self.assertTrue(is_valid)
        self.assertIsNone(error)
    
    def test_valid_select_with_order_by(self):
        """Test SELECT with ORDER BY passes validation"""
        sql = "SELECT * FROM patients ORDER BY registered_date DESC"
        is_valid, error = validate_sql_query(sql)
        self.assertTrue(is_valid)
        self.assertIsNone(error)
    
    def test_valid_select_with_limit(self):
        """Test SELECT with LIMIT passes validation"""
        sql = "SELECT * FROM appointments LIMIT 10"
        is_valid, error = validate_sql_query(sql)
        self.assertTrue(is_valid)
        self.assertIsNone(error)
    
    def test_valid_select_with_aggregate(self):
        """Test SELECT with aggregate functions passes validation"""
        sql = "SELECT COUNT(*), AVG(cost), SUM(total_amount) FROM invoices"
        is_valid, error = validate_sql_query(sql)
        self.assertTrue(is_valid)
        self.assertIsNone(error)
    
    def test_empty_query_rejected(self):
        """Test empty query is rejected"""
        sql = ""
        is_valid, error = validate_sql_query(sql)
        self.assertFalse(is_valid)
        self.assertIsNotNone(error)
    
    def test_insert_query_rejected(self):
        """Test INSERT query is rejected"""
        sql = "INSERT INTO patients (first_name) VALUES ('John')"
        is_valid, error = validate_sql_query(sql)
        self.assertFalse(is_valid)
        self.assertIn("INSERT", error)
    
    def test_update_query_rejected(self):
        """Test UPDATE query is rejected"""
        sql = "UPDATE patients SET city = 'Mumbai' WHERE id = 1"
        is_valid, error = validate_sql_query(sql)
        self.assertFalse(is_valid)
        self.assertIn("UPDATE", error)
    
    def test_delete_query_rejected(self):
        """Test DELETE query is rejected"""
        sql = "DELETE FROM patients WHERE id = 1"
        is_valid, error = validate_sql_query(sql)
        self.assertFalse(is_valid)
        self.assertIn("DELETE", error)
    
    def test_drop_query_rejected(self):
        """Test DROP query is rejected"""
        sql = "DROP TABLE patients"
        is_valid, error = validate_sql_query(sql)
        self.assertFalse(is_valid)
        self.assertIn("DROP", error)
    
    def test_alter_query_rejected(self):
        """Test ALTER query is rejected"""
        sql = "ALTER TABLE patients ADD COLUMN middle_name TEXT"
        is_valid, error = validate_sql_query(sql)
        self.assertFalse(is_valid)
        self.assertIn("ALTER", error)
    
    def test_create_query_rejected(self):
        """Test CREATE query is rejected"""
        sql = "CREATE TABLE test (id INTEGER)"
        is_valid, error = validate_sql_query(sql)
        self.assertFalse(is_valid)
        self.assertIn("CREATE", error)
    
    def test_exec_query_rejected(self):
        """Test EXEC query is rejected"""
        sql = "EXEC sp_who"
        is_valid, error = validate_sql_query(sql)
        self.assertFalse(is_valid)
        self.assertIn("EXEC", error)
    
    def test_system_table_access_rejected(self):
        """Test access to sqlite_master is rejected"""
        sql = "SELECT * FROM sqlite_master"
        is_valid, error = validate_sql_query(sql)
        self.assertFalse(is_valid)
        self.assertIn("system table", error.lower())
    
    def test_multiple_statements_rejected(self):
        """Test multiple SQL statements are rejected"""
        sql = "SELECT * FROM patients; SELECT * FROM doctors"
        is_valid, error = validate_sql_query(sql)
        self.assertFalse(is_valid)
        self.assertIn("multiple", error.lower())
    
    def test_case_insensitive_detection(self):
        """Test dangerous keyword detection is case insensitive"""
        sql = "delete from patients"
        is_valid, error = validate_sql_query(sql)
        self.assertFalse(is_valid)
        self.assertIn("DELETE", error)
    
    def test_grant_query_rejected(self):
        """Test GRANT query is rejected"""
        sql = "GRANT SELECT ON patients TO user"
        is_valid, error = validate_sql_query(sql)
        self.assertFalse(is_valid)
        self.assertIn("GRANT", error)
    
    def test_revoke_query_rejected(self):
        """Test REVOKE query is rejected"""
        sql = "REVOKE SELECT ON patients FROM user"
        is_valid, error = validate_sql_query(sql)
        self.assertFalse(is_valid)
        self.assertIn("REVOKE", error)
    
    def test_shutdown_query_rejected(self):
        """Test SHUTDOWN query is rejected"""
        sql = "SHUTDOWN"
        is_valid, error = validate_sql_query(sql)
        self.assertFalse(is_valid)
        self.assertIn("SHUTDOWN", error)
    
    def test_truncate_query_rejected(self):
        """Test TRUNCATE query is rejected"""
        sql = "TRUNCATE TABLE patients"
        is_valid, error = validate_sql_query(sql)
        self.assertFalse(is_valid)
        self.assertIn("TRUNCATE", error)
    
    def test_select_with_subquery_passes(self):
        """Test SELECT with subquery passes validation"""
        sql = "SELECT * FROM patients WHERE id IN (SELECT patient_id FROM appointments)"
        is_valid, error = validate_sql_query(sql)
        self.assertTrue(is_valid)
        self.assertIsNone(error)
    
    def test_select_with_union_passes(self):
        """Test SELECT with UNION passes validation"""
        sql = "SELECT city FROM patients UNION SELECT city FROM doctors"
        is_valid, error = validate_sql_query(sql)
        self.assertTrue(is_valid)
        self.assertIsNone(error)


if __name__ == '__main__':
    unittest.main()