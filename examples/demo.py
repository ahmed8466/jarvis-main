#!/usr/bin/env python3

import sys
import time
sys.path.append('..')

def print_header(text):
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60 + "\n")

def print_step(num, text):
    print(f"\n[Step {num}] {text}")
    time.sleep(1)

def demo_text_only():
    print_header("Jarvis Demo - Text-Only Mode")
    
    print("This demo shows Jarvis capabilities without requiring")
    print("a microphone or camera. Responses will be printed instead of spoken.\n")
    
    try:
        from core.ai_brain import AIBrain
        
        print_step(1, "Initializing AI Brain...")
        brain = AIBrain()
        print("✓ AI Brain ready")
        
        print_step(2, "Testing conversation...")
        
        test_queries = [
            "Hello, who are you?",
            "What can you help me with?",
            "Tell me a fun fact about artificial intelligence",
            "What's 15 * 37?",
        ]
        
        for i, query in enumerate(test_queries, 1):
            print(f"\n  User: {query}")
            response = brain.chat(query)
            print(f"  Jarvis: {response}")
            time.sleep(2)
        
        print_step(3, "Demo complete!")
        print("\nJarvis is working correctly in text mode.")
        print("To use voice features, run: python jarvis.py")
        
    except Exception as e:
        print(f"\n✗ Error: {e}")
        print("\nMake sure you have:")
        print("1. Set OPENAI_API_KEY in .env file")
        print("2. Installed all dependencies: pip install -r requirements.txt")

def demo_system_commands():
    print_header("Jarvis Demo - System Commands")
    
    print("This demo shows system control capabilities.\n")
    
    try:
        from core.system_control import SystemController
        
        print_step(1, "Initializing System Controller...")
        controller = SystemController()
        print("✓ System Controller ready")
        
        print_step(2, "Getting system information...")
        info = controller.get_system_info()
        print(f"  {info}")
        
        print_step(3, "Getting current time...")
        current_time = controller.get_time()
        print(f"  {current_time}")
        
        print_step(4, "Testing screenshot capability...")
        print("  (Screenshot NOT taken in demo mode)")
        print("  In real mode: controller.take_screenshot()")
        
        print_step(5, "Demo complete!")
        print("\nSystem control features are working correctly.")
        
    except Exception as e:
        print(f"\n✗ Error: {e}")
        print("\nSome system features may require additional dependencies.")

def demo_vision():
    print_header("Jarvis Demo - Vision System")
    
    print("This demo shows camera and vision capabilities.\n")
    
    try:
        from core.vision import VisionSystem
        from core.ai_brain import AIBrain
        
        print_step(1, "Initializing Vision System...")
        vision = VisionSystem()
        
        print_step(2, "Starting camera...")
        if vision.start_camera():
            print("✓ Camera started successfully")
            
            print_step(3, "Capturing image...")
            time.sleep(1)
            image = vision.capture_image()
            
            if image:
                print("✓ Image captured")
                print(f"  Size: {image.size}")
                
                print_step(4, "Testing face detection...")
                faces = vision.detect_faces(image)
                print(f"  Detected {len(faces)} face(s)")
                
                print("\nWould you like AI to analyze the camera view?")
                choice = input("(y/n): ").lower()
                
                if choice == 'y':
                    print_step(5, "Analyzing image with AI...")
                    brain = AIBrain()
                    analysis = brain.analyze_image(image)
                    print(f"\n  AI Analysis: {analysis}")
                
                vision.stop_camera()
                print_step(6, "Demo complete!")
            else:
                print("✗ Could not capture image")
                vision.stop_camera()
        else:
            print("✗ Camera not available")
            print("\nThis is optional - Jarvis works without camera.")
        
    except Exception as e:
        print(f"\n✗ Error: {e}")
        print("\nCamera features are optional.")
        print("Jarvis works fine without them.")

def interactive_menu():
    while True:
        print("\n" + "="*60)
        print("  Jarvis Interactive Demo")
        print("="*60)
        print("\n1. Text-Only Demo (AI conversation)")
        print("2. System Commands Demo")
        print("3. Vision System Demo (requires camera)")
        print("4. Run All Demos")
        print("5. Exit")
        
        choice = input("\nSelect option (1-5): ").strip()
        
        if choice == '1':
            demo_text_only()
        elif choice == '2':
            demo_system_commands()
        elif choice == '3':
            demo_vision()
        elif choice == '4':
            demo_text_only()
            demo_system_commands()
            demo_vision()
        elif choice == '5':
            print("\nGoodbye!")
            break
        else:
            print("\nInvalid choice. Please select 1-5.")

def main():
    print("""
    ╔══════════════════════════════════════════════════════════╗
    ║                                                          ║
    ║              JARVIS - AI Assistant Demo                 ║
    ║                                                          ║
    ║  This demo showcases Jarvis's capabilities without      ║
    ║  requiring full voice setup.                            ║
    ║                                                          ║
    ╚══════════════════════════════════════════════════════════╝
    """)
    
    try:
        interactive_menu()
    except KeyboardInterrupt:
        print("\n\nDemo interrupted. Goodbye!")
    except Exception as e:
        print(f"\n\nError: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
