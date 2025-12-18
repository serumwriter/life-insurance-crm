#!/bin/bash
# -------------------------------
# start_crm.command
# One-click FastAPI server launcher
# Auto-detects FastAPI file
# -------------------------------

PROJECT_DIR="$HOME/CRM_Project"
cd "$PROJECT_DIR" || { echo "❌ Project folder not found!"; exit 1; }

# Activate virtual environment
if [ -f "crm_env/bin/activate" ]; then
    source crm_env/bin/activate
else
    echo "❌ Virtual environment not found. Run setup_crm.command first."
    exit 1
fi

# Find first Python file with 'app = FastAPI()'
API_FILE=$(grep -l "app\s*=\s*FastAPI" *.py | head -n 1)
if [ -z "$API_FILE" ]; then
    echo "❌ No FastAPI app found. Make sure your file defines 'app = FastAPI()'."
    exit 1
fi

API_MODULE="${API_FILE%.py}"

echo "🚀 Starting FastAPI server from $API_FILE..."
uvicorn "$API_MODULE":app --reload --host 127.0.0.1 --port 8000
