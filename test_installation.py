#!/usr/bin/env python3

import sys

def test_imports():
    print("Testing imports...\n")
    
    tests = [
        ("speech_recognition", "SpeechRecognition"),
        ("pyttsx3", "Text-to-Speech"),
        ("pyaudio", "PyAudio"),
        ("cv2", "OpenCV"),
        ("PIL", "Pillow"),
        ("dotenv", "python-dotenv"),
        ("pyautogui", "PyAutoGUI"),
        ("psutil", "psutil"),
        ("pynput", "pynput"),
        ("openai", "OpenAI"),
    ]
    
    failed = []
    passed = []
    
    for module, name in tests:
        try:
            __import__(module)
            print(f"✓ {name}")
            passed.append(name)
        except ImportError as e:
            print(f"✗ {name} - {e}")
            failed.append(name)
    
    print(f"\n{len(passed)}/{len(tests)} tests passed")
    
    if failed:
        print(f"\nFailed imports: {', '.join(failed)}")
        print("\nPlease install missing dependencies:")
        print("pip install -r requirements.txt")
        return False
    
    return True

def test_config():
    print("\n" + "="*50)
    print("Testing configuration...")
    print("="*50 + "\n")
    
    try:
        from config import OPENAI_API_KEY
        
        if OPENAI_API_KEY:
            print("✓ OpenAI API key found")
            if OPENAI_API_KEY.startswith('sk-'):
                print("✓ API key format looks correct")
            else:
                print("⚠ API key format might be incorrect (should start with 'sk-')")
        else:
            print("✗ OpenAI API key not set")
            print("  Please add your API key to .env file")
            print("  OPENAI_API_KEY=sk-your-key-here")
            return False
        
        return True
    except Exception as e:
        print(f"✗ Error loading config: {e}")
        return False

def test_microphone():
    print("\n" + "="*50)
    print("Testing microphone...")
    print("="*50 + "\n")
    
    try:
        import speech_recognition as sr
        
        recognizer = sr.Recognizer()
        mic = sr.Microphone()
        
        print("✓ Microphone initialized")
        
        with mic as source:
            print("  Calibrating for ambient noise...")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            print("✓ Microphone calibration successful")
        
        return True
    except Exception as e:
        print(f"✗ Microphone test failed: {e}")
        print("\nPossible solutions:")
        print("- Check if microphone is connected")
        print("- Check microphone permissions")
        print("- Install system audio dependencies")
        return False

def test_tts():
    print("\n" + "="*50)
    print("Testing text-to-speech...")
    print("="*50 + "\n")
    
    try:
        import pyttsx3
        
        engine = pyttsx3.init()
        print("✓ TTS engine initialized")
        
        voices = engine.getProperty('voices')
        print(f"✓ Found {len(voices)} voice(s)")
        
        return True
    except Exception as e:
        print(f"✗ TTS test failed: {e}")
        return False

def test_camera():
    print("\n" + "="*50)
    print("Testing camera (optional)...")
    print("="*50 + "\n")
    
    try:
        import cv2
        
        camera = cv2.VideoCapture(0)
        
        if camera.isOpened():
            ret, frame = camera.read()
            camera.release()
            
            if ret:
                print("✓ Camera accessible")
                print(f"  Resolution: {frame.shape[1]}x{frame.shape[0]}")
                return True
            else:
                print("⚠ Camera opened but couldn't read frame")
                return False
        else:
            print("⚠ No camera detected (optional feature)")
            return True
    except Exception as e:
        print(f"⚠ Camera test skipped: {e}")
        print("  (Camera is optional)")
        return True

def main():
    print("="*50)
    print("Jarvis Installation Test")
    print("="*50 + "\n")
    
    results = []
    
    results.append(("Imports", test_imports()))
    results.append(("Configuration", test_config()))
    results.append(("Microphone", test_microphone()))
    results.append(("Text-to-Speech", test_tts()))
    results.append(("Camera", test_camera()))
    
    print("\n" + "="*50)
    print("Test Summary")
    print("="*50 + "\n")
    
    for name, passed in results:
        status = "✓ PASS" if passed else "✗ FAIL"
        print(f"{status} - {name}")
    
    critical_tests = ["Imports", "Configuration", "Microphone", "Text-to-Speech"]
    critical_passed = all(passed for name, passed in results if name in critical_tests)
    
    print("\n" + "="*50)
    if critical_passed:
        print("✓ All critical tests passed!")
        print("Jarvis is ready to run!")
        print("\nStart Jarvis with: python jarvis.py")
    else:
        print("✗ Some tests failed")
        print("Please fix the issues above before running Jarvis")
    print("="*50 + "\n")

if __name__ == "__main__":
    main()
