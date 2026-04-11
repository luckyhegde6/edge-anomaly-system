
class SlidingWindow:
    def __init__(self, size=5):
        self.size = size
        self.window = []

    def add(self, value):
        self.window.append(value)
        if len(self.window) > self.size:
            self.window.pop(0)
        return self.window
