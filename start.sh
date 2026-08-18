#!/usr/bin/env bash
set -e

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BACKEND_DIR="$ROOT_DIR/backend"
FRONTEND_DIR="$ROOT_DIR/frontend"

echo "=========================================="
echo "Starting Memory47 Web Application Setup"
echo "=========================================="

# 1. Backend Setup & Start
echo -e "\n[1/4] Setting up Python backend..."
cd "$BACKEND_DIR"

if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

echo "Activating virtual environment and installing dependencies..."
source venv/bin/activate
pip install -r requirements.txt

export PYTHONPATH="$ROOT_DIR"
echo "Generating and running database migrations..."
python manage.py makemigrations accounts workspaces locations inventory events attachments qr_codes depreciation search exports audit --settings=config.settings.dev
python manage.py migrate --settings=config.settings.dev

echo "Starting Django backend server on http://localhost:8000 ..."
python manage.py runserver 0.0.0.0:8000 --settings=config.settings.dev &
BACKEND_PID=$!
cd "$ROOT_DIR"

# 2. Frontend Setup & Start
echo -e "\n[2/4] Setting up Vue frontend..."
cd "$FRONTEND_DIR"

if [ ! -d "node_modules" ]; then
    echo "Installing frontend dependencies..."
    npm install
fi

echo "Starting Vue frontend development server on http://localhost:5173 ..."
npm run dev -- --host 0.0.0.0 &
FRONTEND_PID=$!
cd "$ROOT_DIR"

echo -e "\n=========================================="
echo "Memory47 is now running!"
echo "Frontend: http://localhost:5173"
echo "Backend API: http://localhost:8000"
echo "=========================================="
echo "Press Ctrl+C to stop both servers."

# Trap Ctrl+C and kill both background processes
trap "kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; exit" INT TERM
wait
