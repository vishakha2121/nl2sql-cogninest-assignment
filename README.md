# 🚀 NL2SQL AI Assistant

<div align="center">

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/python-3.10+-green)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-teal)
![React](https://img.shields.io/badge/React-18.2+-blue)
![Vanna AI](https://img.shields.io/badge/Vanna%20AI-2.0-purple)
![License](https://img.shields.io/badge/license-MIT-yellow)

**Convert Natural Language to SQL using AI**

[Features](#features) • [Quick Start](#quick-start) • [API Docs](#api-documentation) • [Testing](#testing) • [Deployment](#deployment)

</div>

---

## 📖 Overview

NL2SQL AI Assistant is a powerful system that allows users to query databases using **plain English**. Built with **Vanna AI 2.0**, **FastAPI**, and **Google Gemini**, it automatically converts natural language questions into SQL queries and returns results with visualizations.

### 🎯 Purpose

This project was developed as part of the **AI/ML Developer Intern assignment for Cogninest AI**, demonstrating:

- ✅ Integration of Vanna AI 2.0 with FastAPI
- ✅ Natural Language to SQL conversion using LLM
- ✅ SQL validation and security measures
- ✅ Interactive frontend with data visualization
- ✅ Production-ready API design

---

## ✨ Features

### Core Features
| Feature | Description |
|---------|-------------|
| 🗣️ **Natural Language** | Ask questions in plain English |
| 🔄 **Real-time SQL** | Instant SQL generation and execution |
| 📊 **Visualizations** | Automatic charts and insights |
| 🔒 **Secure** | SQL validation (SELECT only) |
| 💾 **Export** | CSV/JSON export capabilities |
| 📜 **History** | Track all past queries |

### Tech Stack
| Component | Technology |
|-----------|------------|
| Backend | FastAPI + Python 3.10 |
| NL2SQL | Vanna AI 2.0 |
| LLM | Google Gemini |
| Database | SQLite |
| Frontend | React + Tailwind |
| Charts | Recharts / Plotly |

---

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- Node.js 18+
- Google Gemini API Key ([Get free key](https://aistudio.google.com/apikey))

### Installation (5 minutes)

```bash
# Clone repository
git clone https://github.com/your-username/nl2sql-cogninest-assignment.git
cd nl2sql-cogninest-assignment

# Run setup script
# Windows
scripts\setup.bat

# Linux/Mac
./scripts/setup.sh