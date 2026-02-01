#!/usr/bin/env python3

from commands.base import Command

class WeatherCommand(Command):
    def can_handle(self, text):
        text_lower = text.lower()
        return 'weather' in text_lower or 'temperature' in text_lower
    
    def execute(self, text, jarvis):
        return "I don't have access to real-time weather data yet, but you can ask me to search for the weather online!"

class ReminderCommand(Command):
    def can_handle(self, text):
        text_lower = text.lower()
        return 'remind me' in text_lower or 'set reminder' in text_lower
    
    def execute(self, text, jarvis):
        return "Reminder feature is not implemented yet, but this is where you'd add reminder logic!"

class PlayMusicCommand(Command):
    def can_handle(self, text):
        text_lower = text.lower()
        return 'play music' in text_lower or 'play song' in text_lower
    
    def execute(self, text, jarvis):
        import re
        
        match = re.search(r'play\s+(?:music\s+|song\s+)?(.+)', text.lower())
        if match:
            song = match.group(1)
            jarvis.system_controller.search_web(f"{song} music")
            return f"Searching for {song}"
        
        return "What would you like me to play?"

if __name__ == "__main__":
    print("Example custom commands for Jarvis")
    print("\nTo use these commands:")
    print("1. Import them in jarvis.py")
    print("2. Register them with jarvis.register_command()")
    print("\nExample:")
    print("  from examples.custom_command_example import WeatherCommand")
    print("  jarvis.register_command(WeatherCommand())")
