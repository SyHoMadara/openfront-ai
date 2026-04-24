#!/bin/bash

# Quick Start Script for OpenFront AI Training
# Usage: ./quick_start.sh [simulation|online|resume]

MODE=${1:-simulation}

echo "=================================="
echo "OpenFront AI Training"
echo "=================================="
echo ""

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv .venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source .venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -q -r requirements.txt

# Check GPU availability
echo ""
echo "Checking GPU..."
python3 -c "import torch; print(f'CUDA Available: {torch.cuda.is_available()}'); print(f'Device: {torch.cuda.get_device_name(0) if torch.cuda.is_available() else \"CPU\"}') if torch.cuda.is_available() else print('Using CPU')"

echo ""
echo "=================================="

if [ "$MODE" == "simulation" ]; then
    echo "Starting SIMULATION training..."
    echo "This is fast but uses simplified game logic"
    echo "=================================="
    python3 main.py --mode train
    
elif [ "$MODE" == "online" ]; then
    echo "Starting ONLINE training..."
    echo "Connecting to localhost:8080"
    echo "Make sure OpenFront server is running!"
    echo "=================================="
    echo ""
    echo "To start server: cd ../OpenFrontIO && npm run dev"
    echo ""
    read -p "Press Enter when server is ready..."
    python3 main.py --mode train --online
    
elif [ "$MODE" == "resume" ]; then
    echo "Resuming training from checkpoint..."
    echo "=================================="
    python3 main.py --mode resume --online
    
else
    echo "Unknown mode: $MODE"
    echo "Usage: ./quick_start.sh [simulation|online|resume]"
    exit 1
fi
