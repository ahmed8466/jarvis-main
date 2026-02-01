# Jarvis Architecture

## Overview

Jarvis is a modular voice AI assistant built with Python. It combines multiple technologies to create an interactive, voice-controlled computer assistant.

## Core Technologies

- **Speech Recognition**: Google Speech Recognition API via `speech_recognition` library
- **Text-to-Speech**: `pyttsx3` for offline voice synthesis
- **AI Brain**: OpenAI GPT-4 for natural language understanding and generation
- **Computer Vision**: OpenCV for camera access and image processing
- **System Control**: PyAutoGUI, psutil, and system commands for computer control

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                        Jarvis Main                          │
│                      (jarvis.py)                            │
└────────────┬────────────────────────────────────────────────┘
             │
             ├─────────────┬─────────────┬─────────────┐
             │             │             │             │
    ┌────────▼─────┐  ┌───▼────────┐ ┌─▼──────────┐ ┌▼─────────┐
    │    Speech    │  │    Text    │ │  AI Brain  │ │  Vision  │
    │ Recognition  │  │ to Speech  │ │            │ │  System  │
    └──────────────┘  └────────────┘ └────────────┘ └──────────┘
                                           │
                                     ┌─────▼─────┐
                                     │   OpenAI  │
                                     │    API    │
                                     └───────────┘
             │
    ┌────────▼─────────┐
    │  System Control  │
    │  (pyautogui,     │
    │   psutil, etc.)  │
    └──────────────────┘
             │
    ┌────────▼─────────┐
    │    Commands      │
    │  - System Cmds   │
    │  - Vision Cmds   │
    │  - General Cmds  │
    └──────────────────┘
```

## Module Breakdown

### 1. Core Modules (`core/`)

#### `speech_recognition.py`
- **Purpose**: Convert speech to text
- **Key Classes**:
  - `SpeechRecognizer`: Handles microphone input and Google Speech API
  - `ContinuousListener`: Background thread for continuous listening
- **Dependencies**: `speech_recognition`, `pyaudio`

#### `text_to_speech.py`
- **Purpose**: Convert text to speech output
- **Key Classes**:
  - `TextToSpeech`: Uses pyttsx3 for voice synthesis
- **Features**: Voice selection, rate/volume control, async speaking
- **Dependencies**: `pyttsx3`

#### `ai_brain.py`
- **Purpose**: Natural language understanding and generation
- **Key Classes**:
  - `AIBrain`: OpenAI GPT integration
- **Features**:
  - Conversation history management
  - Vision capabilities (GPT-4 Vision)
  - Context-aware responses
- **Dependencies**: `openai`

#### `vision.py`
- **Purpose**: Camera access and image processing
- **Key Classes**:
  - `VisionSystem`: Camera management and image capture
- **Features**:
  - Real-time camera feed
  - Image capture and save
  - Face detection
  - Thread-safe frame access
- **Dependencies**: `opencv-python`, `PIL`

#### `system_control.py`
- **Purpose**: Computer control and automation
- **Key Classes**:
  - `SystemController`: System-level operations
- **Features**:
  - Open/close applications
  - Web search and browser control
  - Screenshot capture
  - Volume control
  - Keyboard/mouse automation
  - System info retrieval
- **Dependencies**: `pyautogui`, `psutil`, `webbrowser`

### 2. Command System (`commands/`)

The command system uses a plugin-like architecture where each command is a separate class.

#### `base.py`
- Abstract base class for all commands
- Interface: `can_handle(text)` and `execute(text, jarvis)`

#### `system_commands.py`
Commands for system control:
- Application management (open/close)
- Web search and URLs
- Screenshots
- Volume control
- Time and system info

#### `vision_commands.py`
Commands for camera/vision features:
- "What do you see?" - Describe camera view
- "Take a photo" - Capture image
- "Read the text" - OCR functionality
- Face detection

#### `general_commands.py`
General purpose commands:
- Greetings and small talk
- Help and information
- Exit and reset commands

### 3. Main Application (`jarvis.py`)

The main application ties everything together:

1. **Initialization**:
   - Load all core modules
   - Initialize TTS, speech recognition, AI, vision, system control
   - Register all commands

2. **Operation Modes**:
   - **Push-to-Talk**: Hold SPACE to speak
   - **Continuous**: Always listening
   - **Wake Word**: Activate with "Hey Jarvis" (requires additional setup)

3. **Command Processing**:
   ```python
   User Speech → Speech Recognition → Command Matching → 
   Command Execution → Response Generation → TTS Output
   ```

4. **Command Priority**:
   - Commands are sorted by priority
   - Higher priority commands are checked first
   - Prevents conflicts between similar commands

## Configuration (`config.py`)

Centralized configuration:
- API keys
- Voice settings
- Speech recognition parameters
- Camera settings
- AI model settings
- Feature toggles

## Data Flow

### Voice Command Flow
```
1. User speaks
2. Microphone captures audio
3. Speech Recognition converts to text
4. Command system matches text to command
5. Command executes (may use system control, AI, or vision)
6. Response generated
7. TTS speaks response
```

### Vision Command Flow
```
1. User requests vision command ("What do you see?")
2. Camera captures current frame
3. Image sent to AI Brain with vision
4. AI analyzes image using GPT-4 Vision
5. Response generated
6. TTS speaks description
```

## Thread Safety

- Vision system uses threading for continuous camera capture
- Lock mechanisms prevent race conditions
- TTS has thread-safe speaking queue

## Extensibility

### Adding New Commands

1. Create command class inheriting from `Command`
2. Implement `can_handle()` and `execute()`
3. Register in `jarvis.py`

Example:
```python
class MyCommand(Command):
    def can_handle(self, text):
        return "my trigger" in text.lower()
    
    def execute(self, text, jarvis):
        return "My response"
```

### Adding New Core Features

1. Create new module in `core/`
2. Initialize in `Jarvis.__init__()`
3. Create corresponding commands
4. Update config as needed

## Dependencies

### Critical Dependencies
- `openai` - AI capabilities
- `speech_recognition` - Voice input
- `pyttsx3` - Voice output
- `pyaudio` - Audio I/O

### Optional Dependencies
- `opencv-python` - Camera features
- `pvporcupine` - Wake word detection
- `pyautogui` - GUI automation

## Error Handling

- Graceful fallbacks for missing features
- User-friendly error messages
- Logging for debugging
- Safe cleanup on exit

## Security Considerations

- API keys stored in `.env` (not committed)
- Limited system control (no destructive operations without confirmation)
- Camera/microphone access explicit
- User can review all commands before execution

## Performance

- Lazy loading of optional modules
- Threaded operations for non-blocking I/O
- Efficient conversation history management
- Cached speech recognition calibration

## Future Enhancements

Potential areas for improvement:
- Local AI models (Ollama, LLaMA)
- Advanced wake word detection
- Custom voice training
- Home automation integration
- Calendar and reminder system
- Email and messaging integration
- Multi-language support
- Voice cloning
