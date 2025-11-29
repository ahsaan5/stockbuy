#!/bin/bash

# Navigate to frontend directory
cd "$(dirname "$0")/frontend"

# Check if Python's http.server is available
if command -v python3 &> /dev/null; then
    echo "Starting frontend on http://localhost:8000"
    echo "Open your browser and navigate to http://localhost:8000"
    python3 -m http.server 8000
elif command -v python &> /dev/null; then
    echo "Starting frontend on http://localhost:8000"
    echo "Open your browser and navigate to http://localhost:8000"
    python -m http.server 8000
else
    echo "Python not found. Please install Python to run the frontend server."
    exit 1
fi
