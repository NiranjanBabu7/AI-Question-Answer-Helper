# agent/memory.py

class ShortMemory:
    def __init__(self, max_length=3):
        self.buffer = []
        self.max_length = max_length

    def add(self, message: str):
        self.buffer.append(message)
        if len(self.buffer) > self.max_length:
            self.buffer.pop(0)

    def get_context(self):
        return "\n".join(self.buffer)
