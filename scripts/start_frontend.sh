#!/bin/bash
# =====================================================
# Start Frontend Server Script - Linux/Mac
# =====================================================

set -e

echo "🎨 Starting NL2SQL Frontend Server"
echo "=================================="
echo ""

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m'

# Check if node_modules exists
if [ ! -d "frontend/node_modules" ]; then
    echo "❌ Node modules not found. Please run setup.sh first"
    exit 1
fi

# Navigate to frontend
cd frontend

# Check .env file
if [ ! -f ".env" ]; then
    echo "⚠️  .env file not found. Creating default..."
    cat > .env << EOF
VITE_API_URL=http://localhost:8000
VITE_API_VERSION=v1
VITE_APP_NAME=NL2SQL AI Assistant
VITE_APP_VERSION=1.0.0
EOF
    echo "✅ Created .env file"
fi

echo "🌟 Starting Vite dev server on http://localhost:5173"
echo ""

# Start dev server
npm run dev