# Jarvis - Voice AI Assistant

A powerful voice-controlled AI assistant that can control your computer, see through your camera, and have natural conversations with you.

## Features

- 🎤 **Voice Recognition**: Advanced speech-to-text processing
- 🗣️ **Natural Conversation**: AI-powered responses using OpenAI GPT
- 🔊 **Text-to-Speech**: Natural voice output
- 💻 **Computer Control**: Execute commands, open applications, control system
- 📷 **Camera Vision**: See and analyze visual input from your camera
- 🎯 **Wake Word Detection**: Activate with "Hey Jarvis"
- 🔌 **Extensible Commands**: Easy to add custom commands

## Installation

### Prerequisites

- Python 3.8 or higher
- Microphone and speakers/headphones
- Webcam (optional, for vision features)

### Setup

1. Clone the repository:
```bash
git clone <your-repo-url>
cd <repo-name>
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Install system dependencies (Linux):
```bash
sudo apt-get update
sudo apt-get install portaudio19-dev python3-pyaudio espeak ffmpeg
```

4. Install system dependencies (macOS):
```bash
brew install portaudio
```

5. Install system dependencies (Windows):
- PyAudio wheel can be downloaded from [here](https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio)

6. Configure environment variables:
```bash
cp .env.example .env
```

Edit `.env` and add your OpenAI API key:
```
OPENAI_API_KEY=your_actual_api_key
```

## Usage

### Basic Mode (Without Wake Word)
```bash
python jarvis.py
```

Press `Space` to start speaking, then release when done.

### Wake Word Mode (Hands-free)
```bash
python jarvis.py --wake-word
```

Say "Hey Jarvis" to activate, then speak your command.

### With Camera Vision
```bash
python jarvis.py --camera
```

Jarvis will be able to see and analyze what's in front of your camera.

### Full Features
```bash
python jarvis.py --wake-word --camera
```

## Voice Commands

### System Control
- "Open [application name]" - Opens applications
- "Close [application name]" - Closes applications
- "Search for [query]" - Searches the web
- "Volume up/down" - Controls system volume
- "Take a screenshot" - Captures screen
- "What time is it?" - Tells current time
- "Shutdown/restart computer" - Power controls

### Camera Vision
- "What do you see?" - Describes what's in camera view
- "Take a photo" - Captures image from camera
- "Read the text" - OCR text recognition from camera

### General Conversation
- Ask any question for AI-powered responses
- Have natural conversations
- Get information, explanations, and assistance

## Architecture

```
jarvis/
├── core/
│   ├── speech_recognition.py  # Speech-to-text
│   ├── text_to_speech.py      # Text-to-speech
│   ├── ai_brain.py             # AI conversation logic
│   ├── vision.py               # Camera and image processing
│   └── system_control.py       # Computer control commands
├── commands/
│   ├── base.py                 # Command base class
│   ├── system_commands.py      # System control commands
│   ├── vision_commands.py      # Camera-related commands
│   └── general_commands.py     # General purpose commands
├── jarvis.py                   # Main application
└── config.py                   # Configuration settings
```

## Extending Jarvis

Add new commands by creating command classes:

```python
from commands.base import Command

class MyCustomCommand(Command):
    def can_handle(self, text):
        return "my trigger phrase" in text.lower()
    
    def execute(self, text, jarvis):
        # Your command logic here
        return "Response to user"
```

Register in `jarvis.py`:
```python
jarvis.register_command(MyCustomCommand())
```

## Privacy & Security

- All voice processing happens locally except AI responses
- Camera access only when explicitly enabled
- No data is stored or transmitted without your knowledge
- API keys are kept in `.env` and never committed to version control

## Troubleshooting

### Microphone Issues
```bash
python -m speech_recognition
```

### Audio Output Issues
Check your system audio settings and default output device.

### Camera Issues
Ensure camera permissions are granted to Python.

### API Errors
Verify your OpenAI API key is valid and has credits.

## License

MIT License - See LICENSE file for details

## Disclaimer

Use responsibly. Computer control features can execute system commands, so be cautious with voice commands.
