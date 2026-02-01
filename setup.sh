#!/bin/bash

echo "=========================================="
echo "Jarvis AI Assistant - Setup Script"
echo "=========================================="
echo ""

# Check Python version
echo "Checking Python version..."
python3 --version

if [ $? -ne 0 ]; then
    echo "Error: Python 3 is not installed"
    exit 1
fi

# Create virtual environment
echo ""
echo "Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo ""
echo "Upgrading pip..."
pip install --upgrade pip

# Install requirements
echo ""
echo "Installing Python dependencies..."
pip install -r requirements.txt

# Install system dependencies based on OS
echo ""
echo "Detecting operating system..."

if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    echo "Linux detected. Installing system dependencies..."
    echo "You may need to run these commands manually with sudo:"
    echo "  sudo apt-get update"
    echo "  sudo apt-get install -y portaudio19-dev python3-pyaudio espeak ffmpeg"
    
elif [[ "$OSTYPE" == "darwin"* ]]; then
    echo "macOS detected. Installing system dependencies..."
    if command -v brew &> /dev/null; then
        brew install portaudio
    else
        echo "Homebrew not found. Please install portaudio manually."
    fi
    
elif [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
    echo "Windows detected."
    echo "Please download and install PyAudio from:"
    echo "https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio"
fi

# Create .env file if it doesn't exist
echo ""
if [ ! -f .env ]; then
    echo "Creating .env file from template..."
    cp .env.example .env
    echo "Please edit .env and add your OpenAI API key"
else
    echo ".env file already exists"
fi

echo ""
echo "=========================================="
echo "Setup complete!"
echo "=========================================="
echo ""
echo "Next steps:"
echo "1. Edit .env and add your OPENAI_API_KEY"
echo "2. Activate the virtual environment: source venv/bin/activate"
echo "3. Run Jarvis: python jarvis.py"
echo ""
echo "For more options, run: python jarvis.py --help"
echo ""
