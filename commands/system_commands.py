from commands.base import Command
import re

class OpenApplicationCommand(Command):
    def can_handle(self, text):
        return 'open' in text.lower() and any(word in text.lower() for word in ['app', 'application', 'program'])
    
    def execute(self, text, jarvis):
        match = re.search(r'open\s+(?:the\s+)?(?:app\s+|application\s+|program\s+)?(\w+)', text.lower())
        if match:
            app_name = match.group(1)
            result = jarvis.system_controller.open_application(app_name)
            return result
        return "What application would you like me to open?"

class OpenSimpleCommand(Command):
    def can_handle(self, text):
        text_lower = text.lower()
        return text_lower.startswith('open ') and not any(word in text_lower for word in ['http', 'www', '.com', '.org', '.net'])
    
    def execute(self, text, jarvis):
        app_name = text.lower().replace('open ', '').strip()
        result = jarvis.system_controller.open_application(app_name)
        return result
    
    def get_priority(self):
        return 1

class CloseApplicationCommand(Command):
    def can_handle(self, text):
        return 'close' in text.lower() and any(word in text.lower() for word in ['app', 'application', 'program'])
    
    def execute(self, text, jarvis):
        match = re.search(r'close\s+(?:the\s+)?(?:app\s+|application\s+|program\s+)?(\w+)', text.lower())
        if match:
            app_name = match.group(1)
            result = jarvis.system_controller.close_application(app_name)
            return result
        return "What application would you like me to close?"

class CloseSimpleCommand(Command):
    def can_handle(self, text):
        return text.lower().startswith('close ')
    
    def execute(self, text, jarvis):
        app_name = text.lower().replace('close ', '').strip()
        result = jarvis.system_controller.close_application(app_name)
        return result
    
    def get_priority(self):
        return 1

class SearchWebCommand(Command):
    def can_handle(self, text):
        text_lower = text.lower()
        return any(phrase in text_lower for phrase in ['search for', 'search the web', 'google', 'look up'])
    
    def execute(self, text, jarvis):
        text_lower = text.lower()
        
        for phrase in ['search for ', 'search the web for ', 'google ', 'look up ']:
            if phrase in text_lower:
                query = text_lower.split(phrase, 1)[1].strip()
                result = jarvis.system_controller.search_web(query)
                return result
        
        return "What would you like me to search for?"

class OpenWebsiteCommand(Command):
    def can_handle(self, text):
        text_lower = text.lower()
        return ('open' in text_lower and any(domain in text_lower for domain in ['http', 'www', '.com', '.org', '.net'])) or \
               any(phrase in text_lower for phrase in ['go to website', 'visit'])
    
    def execute(self, text, jarvis):
        text_lower = text.lower()
        
        match = re.search(r'(https?://[^\s]+|www\.[^\s]+|[^\s]+\.(com|org|net|io|co)[^\s]*)', text_lower)
        if match:
            url = match.group(1)
            result = jarvis.system_controller.open_website(url)
            return result
        
        return "Please provide a valid website URL"

class ScreenshotCommand(Command):
    def can_handle(self, text):
        text_lower = text.lower()
        return 'screenshot' in text_lower or 'capture screen' in text_lower or 'screen capture' in text_lower
    
    def execute(self, text, jarvis):
        result = jarvis.system_controller.take_screenshot()
        return result

class VolumeUpCommand(Command):
    def can_handle(self, text):
        text_lower = text.lower()
        return 'volume up' in text_lower or 'increase volume' in text_lower or 'louder' in text_lower
    
    def execute(self, text, jarvis):
        result = jarvis.system_controller.volume_up()
        return result

class VolumeDownCommand(Command):
    def can_handle(self, text):
        text_lower = text.lower()
        return 'volume down' in text_lower or 'decrease volume' in text_lower or 'quieter' in text_lower or 'lower volume' in text_lower
    
    def execute(self, text, jarvis):
        result = jarvis.system_controller.volume_down()
        return result

class MuteCommand(Command):
    def can_handle(self, text):
        return 'mute' in text.lower()
    
    def execute(self, text, jarvis):
        result = jarvis.system_controller.mute()
        return result

class TimeCommand(Command):
    def can_handle(self, text):
        text_lower = text.lower()
        return any(phrase in text_lower for phrase in ['what time', 'current time', 'time is it', 'what\'s the time'])
    
    def execute(self, text, jarvis):
        result = jarvis.system_controller.get_time()
        return result

class SystemInfoCommand(Command):
    def can_handle(self, text):
        text_lower = text.lower()
        return any(phrase in text_lower for phrase in ['system info', 'system status', 'how is the system', 'cpu usage', 'memory usage'])
    
    def execute(self, text, jarvis):
        result = jarvis.system_controller.get_system_info()
        return result

class ShutdownCommand(Command):
    def can_handle(self, text):
        text_lower = text.lower()
        return 'shutdown' in text_lower or 'shut down' in text_lower or 'turn off computer' in text_lower
    
    def execute(self, text, jarvis):
        return "I'm not going to shut down your computer without explicit confirmation. Please do this manually."

class RestartCommand(Command):
    def can_handle(self, text):
        text_lower = text.lower()
        return 'restart' in text_lower or 'reboot' in text_lower
    
    def execute(self, text, jarvis):
        return "I'm not going to restart your computer without explicit confirmation. Please do this manually."
