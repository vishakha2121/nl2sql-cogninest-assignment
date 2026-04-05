from fastapi import APIRouter
from typing import List, Dict, Any

router = APIRouter()

SUGGESTED_QUESTIONS = [
    "How many patients do we have?",
    "Show me the top 5 patients by total spending",
    "What is the total revenue?",
    "Show revenue by doctor",
    "Which doctor has the most appointments?",
    "How many cancelled appointments last month?",
    "Which city has the most patients?",
    "Show unpaid invoices",
    "Average treatment cost by specialization",
    "Show monthly appointment count for the past 6 months"
]

@router.get("/suggestions")
async def get_suggestions() -> Dict[str, Any]:
    """
    Get suggested questions
    """
    return {
        "questions": SUGGESTED_QUESTIONS,
        "count": len(SUGGESTED_QUESTIONS)
    }