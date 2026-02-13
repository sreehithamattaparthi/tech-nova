#!/bin/bash
# Start PulseGuard AI Application (Linux/MacOS)

echo ""
echo "========================================"
echo "  Starting PulseGuard AI..."
echo "========================================"
echo ""

# Get script directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "ERROR: Virtual environment not found!"
    echo "Please run install.sh first."
    exit 1
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Start the application
echo "Starting Flask application..."
echo "Open browser: http://localhost:5000"
echo ""
python run.py
