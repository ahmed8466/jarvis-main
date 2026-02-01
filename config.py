import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')
PICOVOICE_ACCESS_KEY = os.getenv('PICOVOICE_ACCESS_KEY', '')

ASSISTANT_NAME = "Jarvis"
WAKE_WORD = "jarvis"

VOICE_SETTINGS = {
    'rate': 175,
    'volume': 0.9,
}

SPEECH_RECOGNITION = {
    'energy_threshold': 4000,
    'pause_threshold': 0.8,
    'phrase_threshold': 0.3,
    'dynamic_energy_threshold': True,
}

CAMERA_SETTINGS = {
    'resolution': (640, 480),
    'fps': 30,
}

AI_SETTINGS = {
    'model': 'gpt-4o-mini',
    'temperature': 0.7,
    'max_tokens': 500,
    'system_prompt': """You are Jarvis, an advanced AI assistant similar to Iron Man's AI.
You are helpful, intelligent, and have a slightly sophisticated personality.
You can control the computer, see through the camera, and help with various tasks.
Keep responses concise and natural for voice conversation.
When describing what you see in images, be detailed but conversational."""
}

COMMANDS_ENABLED = {
    'system_control': True,
    'vision': True,
    'general': True,
}
