#!/bin/bash

# Flask Development Server Startup Script

echo "🚀 Starting Flask Development Server..."
echo "📁 Working directory: $(pwd)"
echo "🐍 Python version: $(python --version)"

# Load environment variables
if [ -f .env ]; then
    echo "📋 Loading environment variables from .env"
    export $(cat .env | grep -v '^#' | xargs)
fi

# Install dependencies if requirements.txt exists
if [ -f requirements.txt ]; then
    echo "📦 Installing dependencies from requirements.txt"
    pip install -r requirements.txt
fi

# Start Flask development server
echo "🌐 Starting Flask app on http://0.0.0.0:${PORT:-5000}"
echo "🔧 Debug mode: ${FLASK_DEBUG:-1}"
echo "🛑 Press CTRL+C to stop the server"
echo ""

python app.py