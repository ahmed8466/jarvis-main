from commands.base import Command

class GreetingCommand(Command):
    def can_handle(self, text):
        text_lower = text.lower()
        greetings = ['hello', 'hi', 'hey', 'greetings', 'good morning', 'good afternoon', 'good evening']
        return any(greeting in text_lower for greeting in greetings) and len(text.split()) < 5
    
    def execute(self, text, jarvis):
        responses = [
            "Hello! How may I assist you today?",
            "Greetings! I'm ready to help.",
            "Hello there! What can I do for you?",
            "Hi! At your service."
        ]
        import random
        return random.choice(responses)
    
    def get_priority(self):
        return 10

class HowAreYouCommand(Command):
    def can_handle(self, text):
        text_lower = text.lower()
        return any(phrase in text_lower for phrase in ['how are you', 'how\'s it going', 'how do you feel'])
    
    def execute(self, text, jarvis):
        return "I'm functioning optimally, thank you for asking. How may I assist you?"

class ThankYouCommand(Command):
    def can_handle(self, text):
        text_lower = text.lower()
        return any(phrase in text_lower for phrase in ['thank you', 'thanks', 'appreciate it'])
    
    def execute(self, text, jarvis):
        responses = [
            "You're welcome!",
            "Happy to help!",
            "My pleasure.",
            "Anytime!"
        ]
        import random
        return random.choice(responses)
    
    def get_priority(self):
        return 10

class WhoAreYouCommand(Command):
    def can_handle(self, text):
        text_lower = text.lower()
        return any(phrase in text_lower for phrase in ['who are you', 'what are you', 'introduce yourself'])
    
    def execute(self, text, jarvis):
        return "I'm Jarvis, your AI assistant. I can control your computer, see through your camera, and help you with various tasks. Just ask!"

class HelpCommand(Command):
    def can_handle(self, text):
        text_lower = text.lower()
        return text_lower in ['help', 'what can you do', 'capabilities', 'features']
    
    def execute(self, text, jarvis):
        return """I can help you with many things:
- Control applications: "Open Chrome", "Close Firefox"
- Search the web: "Search for Python tutorials"
- System controls: "Volume up", "Take a screenshot"
- Tell time: "What time is it?"
- Vision (with camera): "What do you see?", "Take a photo"
- Answer questions and have conversations
Just speak naturally, and I'll do my best to help!"""

class ExitCommand(Command):
    def can_handle(self, text):
        text_lower = text.lower()
        return any(phrase in text_lower for phrase in ['exit', 'quit', 'goodbye', 'bye', 'stop listening'])
    
    def execute(self, text, jarvis):
        jarvis.should_exit = True
        return "Goodbye! Shutting down."
    
    def get_priority(self):
        return 10

class ResetConversationCommand(Command):
    def can_handle(self, text):
        text_lower = text.lower()
        return any(phrase in text_lower for phrase in ['reset conversation', 'clear history', 'forget conversation'])
    
    def execute(self, text, jarvis):
        jarvis.ai_brain.reset_conversation()
        return "Conversation history cleared. Starting fresh!"
