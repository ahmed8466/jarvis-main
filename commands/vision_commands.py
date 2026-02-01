from commands.base import Command

class WhatDoYouSeeCommand(Command):
    def can_handle(self, text):
        text_lower = text.lower()
        return any(phrase in text_lower for phrase in [
            'what do you see',
            'what can you see',
            'describe what you see',
            'look around',
            'what\'s in front',
            'what am i',
            'describe the scene'
        ])
    
    def execute(self, text, jarvis):
        if not jarvis.camera_enabled:
            return "Camera is not enabled. Please start me with --camera option to use vision features."
        
        image = jarvis.vision.capture_image()
        if image is None:
            return "I'm having trouble accessing the camera."
        
        response = jarvis.ai_brain.analyze_image(image, "What do you see in this image? Describe it naturally as if you're looking through your eyes.")
        return response

class TakePhotoCommand(Command):
    def can_handle(self, text):
        text_lower = text.lower()
        return any(phrase in text_lower for phrase in [
            'take a photo',
            'take a picture',
            'capture image',
            'snap a photo'
        ])
    
    def execute(self, text, jarvis):
        if not jarvis.camera_enabled:
            return "Camera is not enabled. Please start me with --camera option."
        
        filename = jarvis.vision.save_image()
        if filename:
            return f"Photo captured and saved as {filename}"
        return "Failed to capture photo"

class ReadTextCommand(Command):
    def can_handle(self, text):
        text_lower = text.lower()
        return any(phrase in text_lower for phrase in [
            'read the text',
            'read what you see',
            'what does it say',
            'read this',
            'ocr'
        ])
    
    def execute(self, text, jarvis):
        if not jarvis.camera_enabled:
            return "Camera is not enabled. Please start me with --camera option."
        
        image = jarvis.vision.capture_image()
        if image is None:
            return "I'm having trouble accessing the camera."
        
        response = jarvis.ai_brain.analyze_image(image, "Read and transcribe any text you see in this image. If there's no text, let me know.")
        return response

class DetectFacesCommand(Command):
    def can_handle(self, text):
        text_lower = text.lower()
        return any(phrase in text_lower for phrase in [
            'detect faces',
            'how many people',
            'who is there',
            'face detection'
        ])
    
    def execute(self, text, jarvis):
        if not jarvis.camera_enabled:
            return "Camera is not enabled. Please start me with --camera option."
        
        faces = jarvis.vision.detect_faces()
        count = len(faces)
        
        if count == 0:
            return "I don't detect any faces in the camera view."
        elif count == 1:
            return "I detect one person in the camera view."
        else:
            return f"I detect {count} people in the camera view."

class AnalyzeImageCommand(Command):
    def can_handle(self, text):
        text_lower = text.lower()
        return any(phrase in text_lower for phrase in [
            'analyze',
            'tell me about',
            'identify',
            'recognize'
        ]) and any(word in text_lower for word in ['image', 'picture', 'photo', 'this', 'that'])
    
    def execute(self, text, jarvis):
        if not jarvis.camera_enabled:
            return "Camera is not enabled. Please start me with --camera option."
        
        image = jarvis.vision.capture_image()
        if image is None:
            return "I'm having trouble accessing the camera."
        
        response = jarvis.ai_brain.analyze_image(image, text)
        return response
