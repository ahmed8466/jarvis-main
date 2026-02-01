# Troubleshooting Guide

This guide helps resolve common issues with Jarvis.

## Table of Contents
- [Installation Issues](#installation-issues)
- [Microphone Issues](#microphone-issues)
- [Speaker/TTS Issues](#speakertts-issues)
- [Camera Issues](#camera-issues)
- [API Issues](#api-issues)
- [Performance Issues](#performance-issues)
- [System-Specific Issues](#system-specific-issues)

---

## Installation Issues

### "No module named X"

**Problem**: Missing Python package

**Solution**:
```bash
# Activate virtual environment
source venv/bin/activate  # Linux/macOS
# or
venv\Scripts\activate  # Windows

# Install requirements
pip install -r requirements.txt
```

### PyAudio Installation Fails

**Linux/Ubuntu**:
```bash
sudo apt-get update
sudo apt-get install portaudio19-dev python3-pyaudio
pip install pyaudio
```

**macOS**:
```bash
brew install portaudio
pip install pyaudio
```

**Windows**:
Download wheel from [here](https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio), then:
```bash
pip install PyAudio‑0.2.11‑cp310‑cp310‑win_amd64.whl
```

### "python3: command not found"

**Solution**: Install Python 3.8 or higher
- **Ubuntu/Debian**: `sudo apt-get install python3 python3-pip`
- **macOS**: `brew install python3`
- **Windows**: Download from [python.org](https://python.org)

---

## Microphone Issues

### "No microphone detected"

**Check**:
1. Microphone is connected
2. Microphone is set as default input device
3. Permissions are granted

**Test microphone**:
```bash
python -m speech_recognition
```

**Linux**: Check ALSA/PulseAudio
```bash
arecord -l  # List recording devices
alsamixer   # Adjust levels
```

**macOS**: System Preferences → Security & Privacy → Microphone

**Windows**: Settings → Privacy → Microphone

### "Speech recognition not working"

**Problem**: Recognition fails or returns no results

**Solutions**:
1. Adjust microphone sensitivity in `config.py`:
```python
SPEECH_RECOGNITION = {
    'energy_threshold': 4000,  # Try 2000-6000
    'dynamic_energy_threshold': True,
}
```

2. Test in quiet environment
3. Speak clearly and closer to microphone
4. Check internet connection (uses Google Speech API)

### "Audio input overrun" error

**Problem**: System can't keep up with audio input

**Solutions**:
1. Close other audio applications
2. Reduce camera resolution if using vision
3. Update audio drivers
4. Try different microphone

---

## Speaker/TTS Issues

### "No audio output" / Can't hear Jarvis

**Check**:
1. Speakers/headphones connected
2. Volume is turned up
3. Default audio output device is correct

**Test TTS**:
```python
import pyttsx3
engine = pyttsx3.init()
engine.say("Test")
engine.runAndWait()
```

**Linux**: Install espeak
```bash
sudo apt-get install espeak
```

### "Voice sounds robotic" / "Wrong voice"

**Solution**: Change voice in code or config
```python
from core.text_to_speech import TextToSpeech
tts = TextToSpeech()
tts.list_voices()  # See available voices
tts.set_voice(0)   # Try different index
```

### TTS is too slow/fast

**Solution**: Adjust rate in `config.py`:
```python
VOICE_SETTINGS = {
    'rate': 175,  # Try 150-200
    'volume': 0.9,
}
```

---

## Camera Issues

### "Camera not accessible"

**Check**:
1. Camera is connected
2. No other application is using camera
3. Permissions are granted

**Test camera**:
```bash
python examples/vision_test.py
```

**Linux**: Check device
```bash
ls -l /dev/video*
v4l2-ctl --list-devices
```

**macOS**: System Preferences → Security & Privacy → Camera

**Windows**: Settings → Privacy → Camera

### "Cannot read frame" / Black screen

**Solutions**:
1. Try different camera index:
```python
vision.start_camera(camera_index=1)  # Try 0, 1, 2
```

2. Check camera resolution in `config.py`:
```python
CAMERA_SETTINGS = {
    'resolution': (640, 480),  # Try (320, 240)
}
```

3. Update OpenCV:
```bash
pip install --upgrade opencv-python
```

---

## API Issues

### "OPENAI_API_KEY not found"

**Solution**:
1. Create `.env` file:
```bash
cp .env.example .env
```

2. Add your key:
```
OPENAI_API_KEY=sk-your-actual-key-here
```

3. Get key from: https://platform.openai.com/api-keys

### "Rate limit exceeded"

**Problem**: Too many API requests

**Solutions**:
1. Wait a few minutes
2. Upgrade OpenAI plan
3. Reduce conversation frequency
4. Use cheaper model in `config.py`:
```python
AI_SETTINGS = {
    'model': 'gpt-3.5-turbo',  # Instead of gpt-4
}
```

### "Insufficient quota" / "No credits"

**Solution**: Add credits to OpenAI account at https://platform.openai.com/account/billing

### API requests are slow

**Solutions**:
1. Check internet connection
2. Reduce max_tokens in config
3. Use faster model
4. Consider local AI model (future feature)

---

## Performance Issues

### High CPU usage

**Solutions**:
1. Disable camera if not needed
2. Reduce camera resolution
3. Close other applications
4. Use push-to-talk instead of continuous listening

### High memory usage

**Solutions**:
1. Clear conversation history: "reset conversation"
2. Restart Jarvis periodically
3. Reduce conversation history in code:
```python
self.ai_brain.max_history = 5  # In ai_brain.py
```

### Slow response time

**Check**:
1. Internet speed (API calls need connection)
2. System resources (CPU, RAM)
3. Background processes

**Solutions**:
1. Use faster AI model
2. Reduce max_tokens
3. Optimize commands (remove slow operations)

---

## System-Specific Issues

### Linux: "Permission denied" for audio/camera

**Solution**: Add user to audio/video groups
```bash
sudo usermod -a -G audio $USER
sudo usermod -a -G video $USER
# Log out and back in
```

### macOS: "Operation not permitted"

**Solution**: Grant permissions
- System Preferences → Security & Privacy
- Grant Terminal/Python access to:
  - Microphone
  - Camera
  - Accessibility (for system control)

### Windows: "Access denied"

**Solution**:
1. Run as Administrator (right-click → Run as administrator)
2. Check Windows Defender permissions
3. Disable antivirus temporarily to test

### WSL (Windows Subsystem for Linux)

**Note**: Audio/camera support in WSL is limited

**Solutions**:
1. Use Windows Python instead
2. Use WSL2 with PulseAudio
3. See: https://github.com/microsoft/WSL/issues/4876

---

## Command Issues

### Commands not recognized

**Check**:
1. Speak clearly
2. Check if command is implemented (say "what can you do?")
3. Check command patterns in code

**Debug**:
Enable debug output by printing recognized text in `jarvis.py`

### Wrong command executed

**Problem**: Similar commands conflict

**Solution**: Adjust command priority or patterns
```python
def get_priority(self):
    return 10  # Higher priority checked first
```

---

## Docker Issues

### "Cannot connect to Docker daemon"

**Solution**: Start Docker
```bash
sudo systemctl start docker
sudo docker ps
```

### Audio not working in Docker

**Note**: Docker audio support is complex

**Solutions**:
1. Use `--device` flags (already in docker-compose.yml)
2. Run natively instead of Docker
3. Use PulseAudio socket mounting

---

## Getting Help

If issues persist:

1. Run the test script:
```bash
python test_installation.py
```

2. Check logs and error messages

3. Search closed issues on GitHub

4. Open new issue with:
   - Error message
   - System info (OS, Python version)
   - Steps to reproduce
   - Output of `python test_installation.py`

5. Include relevant logs:
```bash
python jarvis.py 2>&1 | tee jarvis.log
```

---

## Common Error Messages

### "RuntimeError: Microphone stream read failure"
→ See [Microphone Issues](#microphone-issues)

### "requests.exceptions.ConnectionError"
→ Check internet connection

### "openai.error.AuthenticationError"
→ Check API key in .env file

### "cv2.error: (-215:Assertion failed)"
→ See [Camera Issues](#camera-issues)

### "OSError: [Errno -9996] Invalid input device"
→ Check microphone connection and permissions

---

## Still Having Issues?

Create an issue at: https://github.com/your-repo/jarvis/issues

Include:
- Operating system and version
- Python version (`python --version`)
- Error message
- Steps to reproduce
- Output of test script
