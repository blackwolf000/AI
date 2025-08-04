#!/bin/bash

# Run the Advanced AI Language Model

echo "Starting Advanced AI Language Model..."
echo "======================================"

# Check if Python is installed
if ! command -v python3 &> /dev/null
then
    echo "Python 3 is not installed. Please install Python 3 to run this AI system."
    exit 1
fi

# Check if required modules exist
if [ ! -d "ai_core" ]; then
    echo "AI core modules not found. Please ensure all AI modules are in the 'ai_core' directory."
    exit 1
fi

# Run the main AI system
echo "AI System is starting..."
echo "Type 'quit' or 'exit' to stop the AI system."
echo ""
python3 main.py
