#!/usr/bin/env python3

import sys
sys.path.append('..')

from core.vision import VisionSystem
from core.ai_brain import AIBrain

def main():
    print("Vision System Test")
    print("=" * 50)
    
    print("\nInitializing camera...")
    vision = VisionSystem()
    vision.start_camera()
    
    print("Initializing AI...")
    brain = AIBrain()
    
    print("\nCamera is active. Commands:")
    print("1 - Capture and analyze image")
    print("2 - Save image")
    print("3 - Detect faces")
    print("4 - Show preview (5 seconds)")
    print("q - Quit\n")
    
    try:
        while True:
            choice = input("Enter command: ")
            
            if choice == '1':
                print("Capturing image...")
                image = vision.capture_image()
                if image:
                    print("Analyzing...")
                    result = brain.analyze_image(image)
                    print(f"\nAI: {result}\n")
                else:
                    print("Failed to capture image\n")
            
            elif choice == '2':
                print("Saving image...")
                filename = vision.save_image()
                if filename:
                    print(f"Saved as {filename}\n")
                else:
                    print("Failed to save image\n")
            
            elif choice == '3':
                print("Detecting faces...")
                faces = vision.detect_faces()
                print(f"Found {len(faces)} face(s)\n")
            
            elif choice == '4':
                print("Showing preview for 5 seconds...")
                vision.show_preview(duration=5)
                print("Preview closed\n")
            
            elif choice.lower() == 'q':
                break
    
    finally:
        print("Stopping camera...")
        vision.stop_camera()
        print("Done!")

if __name__ == "__main__":
    main()
