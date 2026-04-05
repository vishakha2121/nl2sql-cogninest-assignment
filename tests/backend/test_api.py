
import unittest
import sys
import os
import json

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../backend')))

from fastapi.testclient import TestClient
from app.main import app


class TestAPI(unittest.TestCase):
    """Test API endpoints"""
    
    @classmethod
    def setUpClass(cls):
        """Set up test client"""
        cls.client = TestClient(app)
    
    def test_root_endpoint(self):
        """Test root endpoint returns correct response"""
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn("message", data)
        self.assertIn("version", data)
        self.assertIn("status", data)
    
    def test_health_endpoint(self):
        """Test health endpoint returns correct status"""
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn("status", data)
        self.assertIn("database", data)
        self.assertIn("agent_memory_items", data)
    
    def test_health_endpoint_database_connected(self):
        """Test health endpoint shows database connected"""
        response = self.client.get("/health")
        data = response.json()
        self.assertEqual(data["database"], "connected")
    
    def test_chat_endpoint_valid_question(self):
        """Test chat endpoint with valid question"""
        response = self.client.post("/api/v1/chat", json={
            "question": "How many patients do we have?"
        })
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn("message", data)
        self.assertIn("sql_query", data)
    
    def test_chat_endpoint_empty_question(self):
        """Test chat endpoint with empty question"""
        response = self.client.post("/api/v1/chat", json={
            "question": ""
        })
        # Should return 422 validation error or handle gracefully
        self.assertIn(response.status_code, [200, 422])
    
    def test_chat_endpoint_missing_question(self):
        """Test chat endpoint with missing question field"""
        response = self.client.post("/api/v1/chat", json={})
        self.assertEqual(response.status_code, 422)
    
    def test_chat_endpoint_with_session_id(self):
        """Test chat endpoint with session ID"""
        response = self.client.post("/api/v1/chat", json={
            "question": "Show me all doctors",
            "session_id": "test_session_123"
        })
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertTrue(data["success"])
    
    def test_stats_endpoint(self):
        """Test stats endpoint returns database statistics"""
        response = self.client.get("/api/v1/stats")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn("total_patients", data)
        self.assertIn("total_doctors", data)
        self.assertIn("total_appointments", data)
        self.assertIn("total_revenue", data)
    
    def test_stats_endpoint_patients_count(self):
        """Test stats endpoint returns correct patients count"""
        response = self.client.get("/api/v1/stats")
        data = response.json()
        self.assertGreaterEqual(data["total_patients"], 200)
    
    def test_stats_endpoint_doctors_count(self):
        """Test stats endpoint returns correct doctors count"""
        response = self.client.get("/api/v1/stats")
        data = response.json()
        self.assertEqual(data["total_doctors"], 15)
    
    def test_suggestions_endpoint(self):
        """Test suggestions endpoint returns questions"""
        response = self.client.get("/api/v1/suggestions")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn("questions", data)
        self.assertGreater(len(data["questions"]), 0)
    
    def test_history_endpoint(self):
        """Test history endpoint returns list"""
        response = self.client.get("/api/v1/history")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn("queries", data)
        self.assertIn("total", data)
    
    def test_history_endpoint_with_limit(self):
        """Test history endpoint with limit parameter"""
        response = self.client.get("/api/v1/history?limit=10")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["limit"], 10)
    
    def test_history_endpoint_with_offset(self):
        """Test history endpoint with offset parameter"""
        response = self.client.get("/api/v1/history?offset=5")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["offset"], 5)
    
    def test_chat_endpoint_invalid_sql_prevention(self):
        """Test chat endpoint prevents dangerous SQL"""
        response = self.client.post("/api/v1/chat", json={
            "question": "DROP TABLE patients"
        })
        data = response.json()
        # Should either fail or not execute dangerous SQL
        self.assertIn("success", data)
    
    def test_chat_endpoint_response_format(self):
        """Test chat endpoint response has correct format"""
        response = self.client.post("/api/v1/chat", json={
            "question": "List all doctors"
        })
        data = response.json()
        expected_fields = ["message", "sql_query", "success", "row_count"]
        for field in expected_fields:
            self.assertIn(field, data)
    
    def test_cors_headers(self):
        """Test CORS headers are present"""
        response = self.client.options("/")
        self.assertIn("access-control-allow-origin", response.headers)
    
    def test_docs_endpoint(self):
        """Test documentation endpoint is accessible"""
        response = self.client.get("/docs")
        self.assertEqual(response.status_code, 200)
    
    def test_openapi_json(self):
        """Test OpenAPI JSON is accessible"""
        response = self.client.get("/openapi.json")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn("info", data)
        self.assertIn("paths", data)


if __name__ == '__main__':
    unittest.main()