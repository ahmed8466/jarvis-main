import subprocess
import platform
import os
import webbrowser
import pyautogui
import psutil
from datetime import datetime
import time

class SystemController:
    def __init__(self):
        self.os_type = platform.system()
        pyautogui.FAILSAFE = True
    
    def open_application(self, app_name):
        try:
            app_name_lower = app_name.lower()
            
            if self.os_type == "Windows":
                common_apps = {
                    'notepad': 'notepad.exe',
                    'calculator': 'calc.exe',
                    'chrome': 'chrome.exe',
                    'firefox': 'firefox.exe',
                    'edge': 'msedge.exe',
                    'explorer': 'explorer.exe',
                    'cmd': 'cmd.exe',
                    'terminal': 'cmd.exe',
                }
                
                app_path = common_apps.get(app_name_lower, app_name)
                subprocess.Popen(app_path)
                
            elif self.os_type == "Darwin":
                common_apps = {
                    'safari': 'Safari',
                    'chrome': 'Google Chrome',
                    'firefox': 'Firefox',
                    'terminal': 'Terminal',
                    'finder': 'Finder',
                    'notes': 'Notes',
                    'calculator': 'Calculator',
                }
                
                app_path = common_apps.get(app_name_lower, app_name)
                subprocess.Popen(['open', '-a', app_path])
                
            elif self.os_type == "Linux":
                common_apps = {
                    'chrome': 'google-chrome',
                    'firefox': 'firefox',
                    'terminal': 'gnome-terminal',
                    'files': 'nautilus',
                    'calculator': 'gnome-calculator',
                    'text editor': 'gedit',
                }
                
                app_path = common_apps.get(app_name_lower, app_name)
                subprocess.Popen([app_path])
            
            return f"Opening {app_name}"
        except Exception as e:
            return f"Error opening {app_name}: {str(e)}"
    
    def close_application(self, app_name):
        try:
            app_name_lower = app_name.lower()
            killed = False
            
            for proc in psutil.process_iter(['name']):
                try:
                    if app_name_lower in proc.info['name'].lower():
                        proc.kill()
                        killed = True
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    pass
            
            if killed:
                return f"Closed {app_name}"
            else:
                return f"Could not find running process for {app_name}"
        except Exception as e:
            return f"Error closing {app_name}: {str(e)}"
    
    def search_web(self, query):
        try:
            url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
            webbrowser.open(url)
            return f"Searching for {query}"
        except Exception as e:
            return f"Error searching: {str(e)}"
    
    def open_website(self, url):
        try:
            if not url.startswith(('http://', 'https://')):
                url = 'https://' + url
            webbrowser.open(url)
            return f"Opening {url}"
        except Exception as e:
            return f"Error opening website: {str(e)}"
    
    def take_screenshot(self, filename=None):
        try:
            if filename is None:
                filename = f"screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            
            screenshot = pyautogui.screenshot()
            screenshot.save(filename)
            return f"Screenshot saved as {filename}"
        except Exception as e:
            return f"Error taking screenshot: {str(e)}"
    
    def type_text(self, text):
        try:
            time.sleep(0.5)
            pyautogui.write(text, interval=0.05)
            return f"Typed: {text}"
        except Exception as e:
            return f"Error typing text: {str(e)}"
    
    def press_key(self, key):
        try:
            pyautogui.press(key)
            return f"Pressed {key}"
        except Exception as e:
            return f"Error pressing key: {str(e)}"
    
    def volume_up(self):
        try:
            if self.os_type == "Darwin":
                os.system("osascript -e 'set volume output volume (output volume of (get volume settings) + 10)'")
            elif self.os_type == "Linux":
                os.system("amixer -D pulse sset Master 10%+")
            elif self.os_type == "Windows":
                from ctypes import cast, POINTER
                from comtypes import CLSCTX_ALL
                from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
                devices = AudioUtilities.GetSpeakers()
                interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
                volume = cast(interface, POINTER(IAudioEndpointVolume))
                current = volume.GetMasterVolumeLevelScalar()
                volume.SetMasterVolumeLevelScalar(min(1.0, current + 0.1), None)
            
            return "Volume increased"
        except Exception as e:
            return f"Error adjusting volume: {str(e)}"
    
    def volume_down(self):
        try:
            if self.os_type == "Darwin":
                os.system("osascript -e 'set volume output volume (output volume of (get volume settings) - 10)'")
            elif self.os_type == "Linux":
                os.system("amixer -D pulse sset Master 10%-")
            elif self.os_type == "Windows":
                from ctypes import cast, POINTER
                from comtypes import CLSCTX_ALL
                from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
                devices = AudioUtilities.GetSpeakers()
                interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
                volume = cast(interface, POINTER(IAudioEndpointVolume))
                current = volume.GetMasterVolumeLevelScalar()
                volume.SetMasterVolumeLevelScalar(max(0.0, current - 0.1), None)
            
            return "Volume decreased"
        except Exception as e:
            return f"Error adjusting volume: {str(e)}"
    
    def mute(self):
        try:
            if self.os_type == "Darwin":
                os.system("osascript -e 'set volume output muted true'")
            elif self.os_type == "Linux":
                os.system("amixer -D pulse set Master mute")
            
            return "Muted"
        except Exception as e:
            return f"Error muting: {str(e)}"
    
    def get_system_info(self):
        try:
            cpu_percent = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory()
            disk = psutil.disk_usage('/')
            
            info = f"CPU usage: {cpu_percent}%. "
            info += f"Memory usage: {memory.percent}%. "
            info += f"Disk usage: {disk.percent}%."
            
            return info
        except Exception as e:
            return f"Error getting system info: {str(e)}"
    
    def get_time(self):
        now = datetime.now()
        return now.strftime("It's %I:%M %p on %A, %B %d, %Y")
    
    def shutdown(self):
        try:
            if self.os_type == "Windows":
                os.system("shutdown /s /t 1")
            elif self.os_type in ["Darwin", "Linux"]:
                os.system("shutdown -h now")
            return "Shutting down the system"
        except Exception as e:
            return f"Error shutting down: {str(e)}"
    
    def restart(self):
        try:
            if self.os_type == "Windows":
                os.system("shutdown /r /t 1")
            elif self.os_type in ["Darwin", "Linux"]:
                os.system("shutdown -r now")
            return "Restarting the system"
        except Exception as e:
            return f"Error restarting: {str(e)}"
