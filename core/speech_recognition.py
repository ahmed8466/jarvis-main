import speech_recognition as sr
from config import SPEECH_RECOGNITION
import threading
import queue

class SpeechRecognizer:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.recognizer.energy_threshold = SPEECH_RECOGNITION['energy_threshold']
        self.recognizer.pause_threshold = SPEECH_RECOGNITION['pause_threshold']
        self.recognizer.phrase_threshold = SPEECH_RECOGNITION['phrase_threshold']
        self.recognizer.dynamic_energy_threshold = SPEECH_RECOGNITION['dynamic_energy_threshold']
        self.microphone = sr.Microphone()
        
        with self.microphone as source:
            print("Calibrating for ambient noise... Please wait.")
            self.recognizer.adjust_for_ambient_noise(source, duration=2)
            print("Calibration complete!")
    
    def listen(self, timeout=None, phrase_time_limit=None):
        try:
            with self.microphone as source:
                print("Listening...")
                audio = self.recognizer.listen(
                    source, 
                    timeout=timeout,
                    phrase_time_limit=phrase_time_limit
                )
                return audio
        except sr.WaitTimeoutError:
            return None
        except Exception as e:
            print(f"Error while listening: {e}")
            return None
    
    def recognize(self, audio):
        if audio is None:
            return None
        
        try:
            print("Recognizing...")
            text = self.recognizer.recognize_google(audio)
            print(f"You said: {text}")
            return text
        except sr.UnknownValueError:
            print("Could not understand audio")
            return None
        except sr.RequestError as e:
            print(f"Error with speech recognition service: {e}")
            return None
        except Exception as e:
            print(f"Error during recognition: {e}")
            return None
    
    def listen_and_recognize(self, timeout=None, phrase_time_limit=None):
        audio = self.listen(timeout=timeout, phrase_time_limit=phrase_time_limit)
        return self.recognize(audio)

class ContinuousListener:
    def __init__(self, speech_recognizer, callback):
        self.speech_recognizer = speech_recognizer
        self.callback = callback
        self.is_listening = False
        self.listen_thread = None
        self.audio_queue = queue.Queue()
    
    def start(self):
        if self.is_listening:
            return
        
        self.is_listening = True
        self.listen_thread = threading.Thread(target=self._listen_loop, daemon=True)
        self.listen_thread.start()
        
        self.process_thread = threading.Thread(target=self._process_loop, daemon=True)
        self.process_thread.start()
    
    def stop(self):
        self.is_listening = False
        if self.listen_thread:
            self.listen_thread.join(timeout=2)
    
    def _listen_loop(self):
        while self.is_listening:
            audio = self.speech_recognizer.listen(timeout=1)
            if audio:
                self.audio_queue.put(audio)
    
    def _process_loop(self):
        while self.is_listening:
            try:
                audio = self.audio_queue.get(timeout=1)
                text = self.speech_recognizer.recognize(audio)
                if text:
                    self.callback(text)
            except queue.Empty:
                continue
            except Exception as e:
                print(f"Error in process loop: {e}")
