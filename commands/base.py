from abc import ABC, abstractmethod

class Command(ABC):
    @abstractmethod
    def can_handle(self, text):
        pass
    
    @abstractmethod
    def execute(self, text, jarvis):
        pass
    
    def get_priority(self):
        return 0
