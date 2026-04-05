#!/bin/bash
# =====================================================
# Start Backend Server Script - Linux/Mac
# =====================================================

set -e

echo "🚀 Starting NL2SQL Backend Server"
echo "=================================="
echo ""

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m'

# Check if virtual environment exists
if [ ! -d "backend/venv" ]; then
    echo "❌ Virtual environment not found. Please run setup.sh first"
    exit 1
fi

# Activate virtual environment
echo "📦 Activating virtual environment..."
cd backend
source venv/bin/activate

# Check .env file
if [ ! -f ".env" ]; then
    echo "⚠️  .env file not found. Please create one with your GOOGLE_API_KEY"
    exit 1
fi

# Load environment variables
export $(grep -v '^#' .env | xargs)

# Check API key
if [ -z "$GOOGLE_API_KEY" ]; then
    echo "❌ GOOGLE_API_KEY not set in .env file"
    exit 1
fi

echo "✅ Environment loaded"
echo ""

# Start server
echo "🌟 Starting FastAPI server on http://localhost:8000"
echo "📖 API Documentation: http://localhost:8000/docs"
echo ""

# Run with uvicorn
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# If uvicorn fails, try with python
if [ $? -ne 0 ]; then
    echo "⚠️  Uvicorn failed, trying with python..."
    python run.py
fi