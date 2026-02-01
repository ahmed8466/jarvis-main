#!/usr/bin/env python3

import argparse
import sys
import threading
from pynput import keyboard

from core.speech_recognition import SpeechRecognizer, ContinuousListener
from core.text_to_speech import TextToSpeech
from core.ai_brain import AIBrain
from core.vision import VisionSystem
from core.system_control import SystemController

from commands.system_commands import (
    OpenApplicationCommand, OpenSimpleCommand, CloseApplicationCommand,
    CloseSimpleCommand, SearchWebCommand, OpenWebsiteCommand,
    ScreenshotCommand, VolumeUpCommand, VolumeDownCommand,
    MuteCommand, TimeCommand, SystemInfoCommand,
    ShutdownCommand, RestartCommand
)
from commands.vision_commands import (
    WhatDoYouSeeCommand, TakePhotoCommand, ReadTextCommand,
    DetectFacesCommand, AnalyzeImageCommand
)
from commands.general_commands import (
    GreetingCommand, HowAreYouCommand, ThankYouCommand,
    WhoAreYouCommand, HelpCommand, ExitCommand, ResetConversationCommand
)

from config import ASSISTANT_NAME, COMMANDS_ENABLED

class Jarvis:
    def __init__(self, camera_enabled=False, wake_word_enabled=False):
        print(f"\n{'='*50}")
        print(f"Initializing {ASSISTANT_NAME}...")
        print(f"{'='*50}\n")
        
        self.camera_enabled = camera_enabled
        self.wake_word_enabled = wake_word_enabled
        self.should_exit = False
        
        print("Loading speech recognition...")
        self.speech_recognizer = SpeechRecognizer()
        
        print("Loading text-to-speech...")
        self.tts = TextToSpeech()
        
        print("Loading AI brain...")
        try:
            self.ai_brain = AIBrain()
        except ValueError as e:
            print(f"\nError: {e}")
            print("Please set your OpenAI API key in the .env file")
            sys.exit(1)
        
        print("Loading system controller...")
        self.system_controller = SystemController()
        
        self.vision = None
        if camera_enabled:
            print("Loading vision system...")
            self.vision = VisionSystem()
            self.vision.start_camera()
        
        self.commands = []
        self._register_commands()
        
        self.listening = False
        self.space_pressed = False
        
        print(f"\n{'='*50}")
        print(f"{ASSISTANT_NAME} is ready!")
        print(f"{'='*50}\n")
        
        self.tts.speak(f"{ASSISTANT_NAME} online. How may I assist you?")
    
    def _register_commands(self):
        if COMMANDS_ENABLED['system_control']:
            self.register_command(OpenApplicationCommand())
            self.register_command(OpenSimpleCommand())
            self.register_command(CloseApplicationCommand())
            self.register_command(CloseSimpleCommand())
            self.register_command(SearchWebCommand())
            self.register_command(OpenWebsiteCommand())
            self.register_command(ScreenshotCommand())
            self.register_command(VolumeUpCommand())
            self.register_command(VolumeDownCommand())
            self.register_command(MuteCommand())
            self.register_command(TimeCommand())
            self.register_command(SystemInfoCommand())
            self.register_command(ShutdownCommand())
            self.register_command(RestartCommand())
        
        if COMMANDS_ENABLED['vision'] and self.camera_enabled:
            self.register_command(WhatDoYouSeeCommand())
            self.register_command(TakePhotoCommand())
            self.register_command(ReadTextCommand())
            self.register_command(DetectFacesCommand())
            self.register_command(AnalyzeImageCommand())
        
        if COMMANDS_ENABLED['general']:
            self.register_command(GreetingCommand())
            self.register_command(HowAreYouCommand())
            self.register_command(ThankYouCommand())
            self.register_command(WhoAreYouCommand())
            self.register_command(HelpCommand())
            self.register_command(ExitCommand())
            self.register_command(ResetConversationCommand())
        
        self.commands.sort(key=lambda x: x.get_priority(), reverse=True)
    
    def register_command(self, command):
        self.commands.append(command)
    
    def process_command(self, text):
        if not text:
            return
        
        for command in self.commands:
            if command.can_handle(text):
                response = command.execute(text, self)
                if response:
                    self.tts.speak(response)
                return
        
        response = self.ai_brain.chat(text)
        self.tts.speak(response)
    
    def run_push_to_talk(self):
        print("\n" + "="*50)
        print("PUSH-TO-TALK MODE")
        print("="*50)
        print("Press and hold SPACE to speak")
        print("Release SPACE when done speaking")
        print("Say 'exit' or 'goodbye' to quit")
        print("="*50 + "\n")
        
        def on_press(key):
            if key == keyboard.Key.space and not self.space_pressed:
                self.space_pressed = True
                print("\n🎤 Listening... (Release SPACE when done)")
        
        def on_release(key):
            if key == keyboard.Key.space and self.space_pressed:
                self.space_pressed = False
                text = self.speech_recognizer.listen_and_recognize(timeout=5, phrase_time_limit=10)
                if text:
                    self.process_command(text)
        
        listener = keyboard.Listener(on_press=on_press, on_release=on_release)
        listener.start()
        
        try:
            while not self.should_exit:
                import time
                time.sleep(0.1)
        except KeyboardInterrupt:
            print("\nShutting down...")
        finally:
            listener.stop()
            self.cleanup()
    
    def run_continuous(self):
        print("\n" + "="*50)
        print("CONTINUOUS LISTENING MODE")
        print("="*50)
        print("Just start speaking!")
        print("Say 'exit' or 'goodbye' to quit")
        print("="*50 + "\n")
        
        continuous_listener = ContinuousListener(
            self.speech_recognizer,
            self.process_command
        )
        
        try:
            continuous_listener.start()
            while not self.should_exit:
                import time
                time.sleep(0.1)
        except KeyboardInterrupt:
            print("\nShutting down...")
        finally:
            continuous_listener.stop()
            self.cleanup()
    
    def run_wake_word(self):
        print("\n" + "="*50)
        print("WAKE WORD MODE")
        print("="*50)
        print(f"Say 'Hey {ASSISTANT_NAME}' to activate")
        print("Then speak your command")
        print("Say 'exit' or 'goodbye' to quit")
        print("="*50 + "\n")
        
        try:
            import pvporcupine
            from config import PICOVOICE_ACCESS_KEY
            
            if not PICOVOICE_ACCESS_KEY:
                print("Warning: PICOVOICE_ACCESS_KEY not set. Falling back to push-to-talk mode.")
                self.run_push_to_talk()
                return
            
            porcupine = pvporcupine.create(
                access_key=PICOVOICE_ACCESS_KEY,
                keywords=['jarvis']
            )
            
            print("Wake word detection is not fully implemented in this version.")
            print("Falling back to continuous listening mode.")
            porcupine.delete()
            
        except Exception as e:
            print(f"Wake word detection not available: {e}")
            print("Falling back to push-to-talk mode.")
        
        self.run_continuous()
    
    def cleanup(self):
        print("\nCleaning up...")
        if self.vision:
            self.vision.stop_camera()
        self.tts.speak("Goodbye!")
        print(f"{ASSISTANT_NAME} shutting down.")

def main():
    parser = argparse.ArgumentParser(description=f'{ASSISTANT_NAME} - Your AI Assistant')
    parser.add_argument('--camera', action='store_true', help='Enable camera/vision features')
    parser.add_argument('--wake-word', action='store_true', help='Enable wake word detection')
    parser.add_argument('--continuous', action='store_true', help='Continuous listening mode (no wake word)')
    
    args = parser.parse_args()
    
    try:
        jarvis = Jarvis(
            camera_enabled=args.camera,
            wake_word_enabled=args.wake_word
        )
        
        if args.wake_word:
            jarvis.run_wake_word()
        elif args.continuous:
            jarvis.run_continuous()
        else:
            jarvis.run_push_to_talk()
            
    except KeyboardInterrupt:
        print("\nInterrupted by user")
    except Exception as e:
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
