# Quick Start Guide

## 1. Install Dependencies

### Option A: Using the setup script (Linux/macOS)
```bash
chmod +x setup.sh
./setup.sh
```

### Option B: Manual installation

1. Create virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install Python packages:
```bash
pip install -r requirements.txt
```

3. Install system dependencies:

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install portaudio19-dev python3-pyaudio espeak ffmpeg
```

**macOS:**
```bash
brew install portaudio
```

**Windows:**
- Download PyAudio wheel from [here](https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio)
- Install it: `pip install downloaded_file.whl`

## 2. Configure API Key

1. Copy the example environment file:
```bash
cp .env.example .env
```

2. Edit `.env` and add your OpenAI API key:
```
OPENAI_API_KEY=sk-your-actual-api-key-here
```

Get your API key from: https://platform.openai.com/api-keys

## 3. Run Jarvis

### Basic Mode (Push-to-Talk)
Press and hold SPACE to speak:
```bash
python jarvis.py
```

### With Camera Vision
```bash
python jarvis.py --camera
```

### Continuous Listening
```bash
python jarvis.py --continuous
```

### All Features
```bash
python jarvis.py --camera --continuous
```

## 4. Try These Commands

Once Jarvis is running, try:

- "Hello Jarvis"
- "What time is it?"
- "Open Chrome"
- "Search for Python tutorials"
- "Volume up"
- "Take a screenshot"
- "What can you do?" (for help)

With camera enabled:
- "What do you see?"
- "Take a photo"
- "Read the text"

## Troubleshooting

### Microphone not working
Test your microphone:
```bash
python -m speech_recognition
```

### "No OpenAI API key" error
Make sure you've:
1. Created a `.env` file
2. Added your API key: `OPENAI_API_KEY=sk-...`
3. The key is valid and has credits

### Camera not working
- Check camera permissions
- Try a different camera: modify `camera_index` in code
- Make sure no other app is using the camera

### Import errors
Make sure you're in the virtual environment:
```bash
source venv/bin/activate  # Linux/macOS
# or
venv\Scripts\activate  # Windows
```

Then reinstall dependencies:
```bash
pip install -r requirements.txt
```

## Need Help?

Run with `--help` to see all options:
```bash
python jarvis.py --help
```

Check the full README.md for detailed documentation.
