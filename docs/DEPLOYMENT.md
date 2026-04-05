# Deployment Guide - NL2SQL Assistant

## 🚀 Deployment Options

### Option 1: Local Deployment (Development)

**Best for:** Testing and development

```bash
# Backend
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000

# Frontend
cd frontend
npm install
npm run dev