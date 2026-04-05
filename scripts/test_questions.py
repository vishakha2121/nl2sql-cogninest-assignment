#!/usr/bin/env python3
"""
Test Questions Script
Runs the 20 test questions and generates a report
"""

import os
import sys
import json
import time
import requests
from datetime import datetime

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Test questions from assignment
TEST_QUESTIONS = [
    "How many patients do we have?",
    "List all doctors and their specializations",
    "Show me appointments for last month",
    "Which doctor has the most appointments?",
    "What is the total revenue?",
    "Show revenue by doctor",
    "How many cancelled appointments last quarter?",
    "Top 5 patients by spending",
    "Average treatment cost by specialization",
    "Show monthly appointment count for the past 6 months",
    "Which city has the most patients?",
    "List patients who visited more than 3 times",
    "Show unpaid invoices",
    "What percentage of appointments are no-shows?",
    "Show the busiest day of the week for appointments",
    "Revenue trend by month",
    "Average appointment duration by doctor",
    "List patients with overdue invoices",
    "Compare revenue between departments",
    "Show patient registration trend by month"
]

API_URL = "http://localhost:8000/api/v1/chat"


def test_question(question, index):
    """Test a single question and return result"""
    
    print(f"\n📝 Testing Question {index}/20: {question[:50]}...")
    
    try:
        start_time = time.time()
        
        response = requests.post(
            API_URL,
            json={"question": question},
            timeout=60
        )
        
        end_time = time.time()
        response_time = end_time - start_time
        
        if response.status_code == 200:
            data = response.json()
            
            result = {
                "question": question,
                "status": "PASS" if data.get("success", False) else "FAIL",
                "response_time": round(response_time, 2),
                "sql_query": data.get("sql_query", ""),
                "row_count": data.get("row_count", 0),
                "message": data.get("message", ""),
                "error": data.get("error", None)
            }
            
            status_icon = "✅" if result["status"] == "PASS" else "❌"
            print(f"  {status_icon} {result['status']} - {result['row_count']} rows - {result['response_time']}s")
            
            return result
        else:
            print(f"  ❌ FAIL - HTTP {response.status_code}")
            return {
                "question": question,
                "status": "FAIL",
                "error": f"HTTP {response.status_code}"
            }
            
    except requests.exceptions.ConnectionError:
        print(f"  ❌ FAIL - Cannot connect to backend. Is it running?")
        return {
            "question": question,
            "status": "FAIL",
            "error": "Connection failed"
        }
    except Exception as e:
        print(f"  ❌ FAIL - {str(e)}")
        return {
            "question": question,
            "status": "FAIL",
            "error": str(e)
        }


def check_backend_health():
    """Check if backend is running"""
    
    try:
        response = requests.get("http://localhost:8000/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Backend is healthy")
            print(f"   Database: {data.get('database', 'unknown')}")
            print(f"   Memory items: {data.get('agent_memory_items', 0)}")
            return True
    except:
        pass
    
    print("❌ Backend is not running!")
    print("   Please start the backend first: ./scripts/start_backend.sh")
    return False


def generate_report(results):
    """Generate test report"""
    
    passed = sum(1 for r in results if r["status"] == "PASS")
    failed = len(results) - passed
    success_rate = (passed / len(results)) * 100 if results else 0
    
    avg_response_time = sum(r.get("response_time", 0) for r in results) / len(results) if results else 0
    
    report = f"""
# 20 Questions Test Report

## Summary

| Metric | Value |
|--------|-------|
| **Test Date** | {datetime.now().strftime("%Y-%m-%d %H:%M:%S")} |
| **Total Questions** | {len(results)} |
| **Passed** | {passed} |
| **Failed** | {failed} |
| **Success Rate** | {success_rate:.1f}% |
| **Average Response Time** | {avg_response_time:.2f} seconds |

## Detailed Results

| # | Status | Question | Rows | Time (s) |
|---|--------|----------|------|----------|
"""
    
    for i, result in enumerate(results, 1):
        status_icon = "✅" if result["status"] == "PASS" else "❌"
        question_short = result["question"][:50] + "..." if len(result["question"]) > 50 else result["question"]
        row_count = result.get("row_count", "N/A")
        response_time = result.get("response_time", "N/A")
        
        report += f"| {i} | {status_icon} {result['status']} | {question_short} | {row_count} | {response_time} |\n"
    
    # Add failed questions details
    failed_results = [r for r in results if r["status"] == "FAIL"]
    if failed_results:
        report += f"""
## Failed Questions Details

"""
        for result in failed_results:
            report += f"### ❌ {result['question']}\n"
            report += f"- Error: {result.get('error', 'Unknown error')}\n"
            if result.get('sql_query'):
                report += f"- SQL Generated: ```sql\n{result['sql_query']}\n```\n"
            report += "\n"
    
    # Add SQL queries for passed questions
    report += f"""
## Sample SQL Queries (Passed Questions)

"""
    passed_results = [r for r in results if r["status"] == "PASS" and r.get("sql_query")]
    for result in passed_results[:5]:  # Show first 5
        report += f"### {result['question']}\n"
        report += f"```sql\n{result['sql_query']}\n```\n\n"
    
    return report


def save_report(report):
    """Save report to file"""
    
    report_dir = os.path.join(os.path.dirname(__file__), '../docs')
    if not os.path.exists(report_dir):
        os.makedirs(report_dir)
    
    report_path = os.path.join(report_dir, 'TEST_REPORT.md')
    
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write(report)
    
    print(f"\n📄 Report saved to: {report_path}")
    return report_path


def main():
    """Main function"""
    
    print("=" * 60)
    print("🧪 NL2SQL Assistant - 20 Questions Test")
    print("=" * 60)
    print("")
    
    # Check backend health
    if not check_backend_health():
        sys.exit(1)
    
    print("\n" + "=" * 60)
    print("Starting tests...")
    print("=" * 60)
    
    results = []
    
    for i, question in enumerate(TEST_QUESTIONS, 1):
        result = test_question(question, i)
        results.append(result)
        
        # Small delay between requests
        time.sleep(0.5)
    
    # Print summary
    print("\n" + "=" * 60)
    print("📊 Test Summary")
    print("=" * 60)
    
    passed = sum(1 for r in results if r["status"] == "PASS")
    failed = len(results) - passed
    
    print(f"\n✅ Passed: {passed}/{len(results)}")
    print(f"❌ Failed: {failed}/{len(results)}")
    print(f"📈 Success Rate: {(passed/len(results))*100:.1f}%")
    
    # Generate and save report
    report = generate_report(results)
    report_path = save_report(report)
    
    print(f"\n✨ Test completed!")
    print(f"📝 Full report available at: {report_path}")
    
    # Return exit code
    if failed > 0:
        sys.exit(1)
    else:
        sys.exit(0)


if __name__ == "__main__":
    main()