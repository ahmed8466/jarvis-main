import pyttsx3
from config import VOICE_SETTINGS
import threading

class TextToSpeech:
    def __init__(self):
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', VOICE_SETTINGS['rate'])
        self.engine.setProperty('volume', VOICE_SETTINGS['volume'])
        
        voices = self.engine.getProperty('voices')
        if voices:
            for voice in voices:
                if 'male' in voice.name.lower() and 'english' in voice.name.lower():
                    self.engine.setProperty('voice', voice.id)
                    break
        
        self.is_speaking = False
        self.lock = threading.Lock()
    
    def speak(self, text, async_mode=False):
        if async_mode:
            thread = threading.Thread(target=self._speak_sync, args=(text,), daemon=True)
            thread.start()
        else:
            self._speak_sync(text)
    
    def _speak_sync(self, text):
        with self.lock:
            try:
                self.is_speaking = True
                print(f"Jarvis: {text}")
                self.engine.say(text)
                self.engine.runAndWait()
            except Exception as e:
                print(f"Error in text-to-speech: {e}")
            finally:
                self.is_speaking = False
    
    def stop(self):
        try:
            self.engine.stop()
        except:
            pass
    
    def set_voice(self, voice_index=0):
        voices = self.engine.getProperty('voices')
        if voices and 0 <= voice_index < len(voices):
            self.engine.setProperty('voice', voices[voice_index].id)
    
    def set_rate(self, rate):
        self.engine.setProperty('rate', rate)
    
    def set_volume(self, volume):
        self.engine.setProperty('volume', volume)
    
    def list_voices(self):
        voices = self.engine.getProperty('voices')
        for i, voice in enumerate(voices):
            print(f"{i}: {voice.name} ({voice.id})")
