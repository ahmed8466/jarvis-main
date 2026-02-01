from openai import OpenAI
from config import OPENAI_API_KEY, AI_SETTINGS
import base64
from io import BytesIO
from PIL import Image

class AIBrain:
    def __init__(self):
        if not OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY not found. Please set it in .env file")
        
        self.client = OpenAI(api_key=OPENAI_API_KEY)
        self.conversation_history = [
            {"role": "system", "content": AI_SETTINGS['system_prompt']}
        ]
        self.max_history = 10
    
    def chat(self, message, image=None):
        try:
            if image is not None:
                response = self._chat_with_vision(message, image)
            else:
                response = self._chat_text_only(message)
            
            return response
        except Exception as e:
            print(f"Error in AI chat: {e}")
            return f"I apologize, but I encountered an error: {str(e)}"
    
    def _chat_text_only(self, message):
        self.conversation_history.append({"role": "user", "content": message})
        
        response = self.client.chat.completions.create(
            model=AI_SETTINGS['model'],
            messages=self.conversation_history,
            temperature=AI_SETTINGS['temperature'],
            max_tokens=AI_SETTINGS['max_tokens']
        )
        
        assistant_message = response.choices[0].message.content
        self.conversation_history.append({"role": "assistant", "content": assistant_message})
        
        self._trim_history()
        
        return assistant_message
    
    def _chat_with_vision(self, message, image):
        base64_image = self._encode_image(image)
        
        vision_message = {
            "role": "user",
            "content": [
                {"type": "text", "text": message},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{base64_image}"
                    }
                }
            ]
        }
        
        messages = self.conversation_history + [vision_message]
        
        response = self.client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            temperature=AI_SETTINGS['temperature'],
            max_tokens=AI_SETTINGS['max_tokens']
        )
        
        assistant_message = response.choices[0].message.content
        
        self.conversation_history.append({"role": "user", "content": message})
        self.conversation_history.append({"role": "assistant", "content": assistant_message})
        
        self._trim_history()
        
        return assistant_message
    
    def _encode_image(self, image):
        if isinstance(image, str):
            with open(image, "rb") as image_file:
                return base64.b64encode(image_file.read()).decode('utf-8')
        elif isinstance(image, Image.Image):
            buffered = BytesIO()
            image.save(buffered, format="JPEG")
            return base64.b64encode(buffered.getvalue()).decode('utf-8')
        elif isinstance(image, bytes):
            return base64.b64encode(image).decode('utf-8')
        else:
            raise ValueError("Unsupported image type")
    
    def _trim_history(self):
        if len(self.conversation_history) > self.max_history:
            self.conversation_history = [self.conversation_history[0]] + \
                                        self.conversation_history[-(self.max_history-1):]
    
    def reset_conversation(self):
        self.conversation_history = [
            {"role": "system", "content": AI_SETTINGS['system_prompt']}
        ]
    
    def analyze_image(self, image, prompt="What do you see in this image? Describe it in detail."):
        return self.chat(prompt, image=image)
