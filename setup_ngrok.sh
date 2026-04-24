#!/bin/bash

# Setup script for running OpenFront with Ngrok
# Run this on your local PC

echo "=========================================="
echo "OpenFront + Ngrok Setup"
echo "=========================================="

# Check if OpenFrontIO directory exists
if [ ! -d "../OpenFrontIO" ]; then
    echo "❌ OpenFrontIO directory not found!"
    echo "Please make sure you're in the openfront directory"
    echo "and OpenFrontIO is in the parent directory"
    exit 1
fi

# Check if ngrok is installed
if ! command -v ngrok &> /dev/null; then
    echo "❌ ngrok is not installed!"
    echo ""
    echo "Install ngrok:"
    echo "  Mac: brew install ngrok"
    echo "  Linux: snap install ngrok"
    echo "  Windows: Download from https://ngrok.com/download"
    exit 1
fi

echo "✅ Prerequisites check passed"
echo ""

# Instructions
echo "=========================================="
echo "Setup Instructions"
echo "=========================================="
echo ""
echo "You need TWO terminal windows:"
echo ""
echo "Terminal 1 - Game Server:"
echo "  cd ../OpenFrontIO"
echo "  npm run dev"
echo ""
echo "Terminal 2 - Ngrok Tunnel:"
echo "  ngrok http 8080"
echo ""
echo "=========================================="
echo ""

read -p "Have you started the game server? (y/n) " -n 1 -r
echo
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "Please start the game server first:"
    echo "  cd ../OpenFrontIO && npm run dev"
    exit 1
fi

echo ""
echo "Starting ngrok tunnel..."
echo ""
echo "⚠️  IMPORTANT: Copy the 'Forwarding' URL from ngrok output"
echo "   Example: wss://abc123.ngrok.io"
echo ""
echo "Press Ctrl+C to stop ngrok when done training"
echo ""
echo "=========================================="
echo ""

# Start ngrok
ngrok http 8080
