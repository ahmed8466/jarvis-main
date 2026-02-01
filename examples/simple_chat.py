#!/usr/bin/env python3

import sys
sys.path.append('..')

from core.ai_brain import AIBrain
from core.text_to_speech import TextToSpeech

def main():
    print("Simple Jarvis Chat Example")
    print("=" * 50)
    print("Type your messages (or 'quit' to exit)\n")
    
    brain = AIBrain()
    tts = TextToSpeech()
    
    while True:
        user_input = input("You: ")
        
        if user_input.lower() in ['quit', 'exit', 'bye']:
            tts.speak("Goodbye!")
            break
        
        if not user_input.strip():
            continue
        
        response = brain.chat(user_input)
        print(f"Jarvis: {response}\n")
        tts.speak(response)

if __name__ == "__main__":
    main()
