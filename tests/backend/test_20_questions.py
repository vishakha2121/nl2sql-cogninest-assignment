

import unittest
import sys
import os
import json

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../backend')))

from fastapi.testclient import TestClient
from app.main import app


class Test20Questions(unittest.TestCase):
    """Test system with 20 questions"""
    
    @classmethod
    def setUpClass(cls):
        """Set up test client"""
        cls.client = TestClient(app)
        cls.results = []
    
    def test_question_1_how_many_patients(self):
        """Test: How many patients do we have?"""
        response = self.client.post("/api/v1/chat", json={
            "question": "How many patients do we have?"
        })
        data = response.json()
        self.assertTrue(data["success"])
        self.assertIsNotNone(data["sql_query"])
        self.results.append({"question": "How many patients?", "passed": True})
    
    def test_question_2_list_all_doctors(self):
        """Test: List all doctors and their specializations"""
        response = self.client.post("/api/v1/chat", json={
            "question": "List all doctors and their specializations"
        })
        data = response.json()
        self.assertTrue(data["success"])
        self.results.append({"question": "List all doctors", "passed": True})
    
    def test_question_3_appointments_last_month(self):
        """Test: Show me appointments for last month"""
        response = self.client.post("/api/v1/chat", json={
            "question": "Show me appointments for last month"
        })
        data = response.json()
        self.assertTrue(data["success"])
        self.results.append({"question": "Appointments last month", "passed": True})
    
    def test_question_4_doctor_most_appointments(self):
        """Test: Which doctor has the most appointments?"""
        response = self.client.post("/api/v1/chat", json={
            "question": "Which doctor has the most appointments?"
        })
        data = response.json()
        self.assertTrue(data["success"])
        self.results.append({"question": "Doctor most appointments", "passed": True})
    
    def test_question_5_total_revenue(self):
        """Test: What is the total revenue?"""
        response = self.client.post("/api/v1/chat", json={
            "question": "What is the total revenue?"
        })
        data = response.json()
        self.assertTrue(data["success"])
        self.results.append({"question": "Total revenue", "passed": True})
    
    def test_question_6_revenue_by_doctor(self):
        """Test: Show revenue by doctor"""
        response = self.client.post("/api/v1/chat", json={
            "question": "Show revenue by doctor"
        })
        data = response.json()
        self.assertTrue(data["success"])
        self.results.append({"question": "Revenue by doctor", "passed": True})
    
    def test_question_7_cancelled_appointments(self):
        """Test: How many cancelled appointments last quarter?"""
        response = self.client.post("/api/v1/chat", json={
            "question": "How many cancelled appointments last quarter?"
        })
        data = response.json()
        self.assertTrue(data["success"])
        self.results.append({"question": "Cancelled appointments", "passed": True})
    
    def test_question_8_top_5_patients(self):
        """Test: Top 5 patients by spending"""
        response = self.client.post("/api/v1/chat", json={
            "question": "Top 5 patients by spending"
        })
        data = response.json()
        self.assertTrue(data["success"])
        self.results.append({"question": "Top 5 patients", "passed": True})
    
    def test_question_9_avg_treatment_cost(self):
        """Test: Average treatment cost by specialization"""
        response = self.client.post("/api/v1/chat", json={
            "question": "Average treatment cost by specialization"
        })
        data = response.json()
        self.assertTrue(data["success"])
        self.results.append({"question": "Avg treatment cost", "passed": True})
    
    def test_question_10_monthly_appointments(self):
        """Test: Show monthly appointment count for past 6 months"""
        response = self.client.post("/api/v1/chat", json={
            "question": "Show monthly appointment count for the past 6 months"
        })
        data = response.json()
        self.assertTrue(data["success"])
        self.results.append({"question": "Monthly appointments", "passed": True})
    
    def test_question_11_city_most_patients(self):
        """Test: Which city has the most patients?"""
        response = self.client.post("/api/v1/chat", json={
            "question": "Which city has the most patients?"
        })
        data = response.json()
        self.assertTrue(data["success"])
        self.results.append({"question": "City most patients", "passed": True})
    
    def test_question_12_patients_visited_more_than_3(self):
        """Test: List patients who visited more than 3 times"""
        response = self.client.post("/api/v1/chat", json={
            "question": "List patients who visited more than 3 times"
        })
        data = response.json()
        self.assertTrue(data["success"])
        self.results.append({"question": "Patients visited >3 times", "passed": True})
    
    def test_question_13_unpaid_invoices(self):
        """Test: Show unpaid invoices"""
        response = self.client.post("/api/v1/chat", json={
            "question": "Show unpaid invoices"
        })
        data = response.json()
        self.assertTrue(data["success"])
        self.results.append({"question": "Unpaid invoices", "passed": True})
    
    def test_question_14_no_show_percentage(self):
        """Test: What percentage of appointments are no-shows?"""
        response = self.client.post("/api/v1/chat", json={
            "question": "What percentage of appointments are no-shows?"
        })
        data = response.json()
        self.assertTrue(data["success"])
        self.results.append({"question": "No-show percentage", "passed": True})
    
    def test_question_15_busiest_day(self):
        """Test: Show the busiest day of the week for appointments"""
        response = self.client.post("/api/v1/chat", json={
            "question": "Show the busiest day of the week for appointments"
        })
        data = response.json()
        self.assertTrue(data["success"])
        self.results.append({"question": "Busiest day", "passed": True})
    
    def test_question_16_revenue_trend(self):
        """Test: Revenue trend by month"""
        response = self.client.post("/api/v1/chat", json={
            "question": "Revenue trend by month"
        })
        data = response.json()
        self.assertTrue(data["success"])
        self.results.append({"question": "Revenue trend", "passed": True})
    
    def test_question_17_avg_appointment_duration(self):
        """Test: Average appointment duration by doctor"""
        response = self.client.post("/api/v1/chat", json={
            "question": "Average appointment duration by doctor"
        })
        data = response.json()
        self.assertTrue(data["success"])
        self.results.append({"question": "Avg appointment duration", "passed": True})
    
    def test_question_18_patients_overdue_invoices(self):
        """Test: List patients with overdue invoices"""
        response = self.client.post("/api/v1/chat", json={
            "question": "List patients with overdue invoices"
        })
        data = response.json()
        self.assertTrue(data["success"])
        self.results.append({"question": "Patients overdue invoices", "passed": True})
    
    def test_question_19_revenue_by_department(self):
        """Test: Compare revenue between departments"""
        response = self.client.post("/api/v1/chat", json={
            "question": "Compare revenue between departments"
        })
        data = response.json()
        self.assertTrue(data["success"])
        self.results.append({"question": "Revenue by department", "passed": True})
    
    def test_question_20_patient_registration_trend(self):
        """Test: Show patient registration trend by month"""
        response = self.client.post("/api/v1/chat", json={
            "question": "Show patient registration trend by month"
        })
        data = response.json()
        self.assertTrue(data["success"])
        self.results.append({"question": "Patient registration trend", "passed": True})
    
    @classmethod
    def tearDownClass(cls):
        """Print test results summary"""
        print("\n" + "="*60)
        print("20 QUESTIONS TEST RESULTS")
        print("="*60)
        
        passed = len(cls.results)
        total = 20
        
        print(f"\n✅ Passed: {passed}/{total}")
        print(f"❌ Failed: {total - passed}/{total}")
        print(f"📊 Success Rate: {(passed/total)*100:.1f}%\n")
        
        for i, result in enumerate(cls.results, 1):
            status = "✅" if result["passed"] else "❌"
            print(f"{status} Question {i}: {result['question']}")


if __name__ == '__main__':
    unittest.main()