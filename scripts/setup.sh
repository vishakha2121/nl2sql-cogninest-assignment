#!/bin/bash
# =====================================================
# Setup Script for NL2SQL Assistant - Linux/Mac
# =====================================================

set -e

echo "🚀 NL2SQL Assistant Setup Script (Linux/Mac)"
echo "=============================================="
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_success() { echo -e "${GREEN}✅ $1${NC}"; }
print_error() { echo -e "${RED}❌ $1${NC}"; }
print_info() { echo -e "${BLUE}ℹ️ $1${NC}"; }
print_warning() { echo -e "${YELLOW}⚠️ $1${NC}"; }

# Step 1: Check Python version
print_info "Checking Python version..."
if command -v python3 &>/dev/null; then
    PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
    print_success "Python $PYTHON_VERSION found"
else
    print_error "Python 3 not found. Please install Python 3.10+"
    exit 1
fi

# Step 2: Check Node.js
print_info "Checking Node.js version..."
if command -v node &>/dev/null; then
    NODE_VERSION=$(node --version)
    print_success "Node.js $NODE_VERSION found"
else
    print_error "Node.js not found. Please install Node.js 18+"
    exit 1
fi

# Step 3: Create virtual environment
print_info "Creating Python virtual environment..."
cd backend
python3 -m venv venv
source venv/bin/activate
print_success "Virtual environment created"

# Step 4: Install backend dependencies
print_info "Installing backend dependencies..."
pip install --upgrade pip
pip install -r requirements.txt
print_success "Backend dependencies installed"

# Step 5: Check .env file
print_info "Checking .env file..."
if [ ! -f ".env" ]; then
    print_warning ".env file not found. Creating from template..."
    cp .env.example .env
    print_warning "Please edit backend/.env and add your GOOGLE_API_KEY"
fi

# Step 6: Setup database
print_info "Setting up database..."
python -c "from app.core.database.setup_database import setup_database; setup_database()"
print_success "Database setup complete"

# Step 7: Seed agent memory
print_info "Seeding agent memory..."
python app/core/seeds/seed_memory.py
print_success "Agent memory seeded"

# Step 8: Install frontend dependencies
print_info "Installing frontend dependencies..."
cd ../frontend
npm install
print_success "Frontend dependencies installed"

# Step 9: Create frontend .env
print_info "Creating frontend .env file..."
if [ ! -f ".env" ]; then
    cat > .env << EOF
VITE_API_URL=http://localhost:8000
VITE_API_VERSION=v1
VITE_APP_NAME=NL2SQL AI Assistant
VITE_APP_VERSION=1.0.0
EOF
    print_success "Frontend .env file created"
fi

cd ..

echo ""
print_success "=========================================="
print_success "Setup Complete! 🎉"
print_success "=========================================="
echo ""
print_info "Next steps:"
echo "1. Edit backend/.env and add your GOOGLE_API_KEY"
echo "2. Run ./scripts/start_backend.sh to start backend"
echo "3. Run ./scripts/start_frontend.sh to start frontend"
echo ""
print_info "Or run both with:"
echo "   ./scripts/start_backend.sh &"
echo "   ./scripts/start_frontend.sh &"