class Batcher:
    def __init__(self, batch_size=10):
        self.batch_size = batch_size
        self.buffer = []
    
    def add(self, item):
        self.buffer.append(item)
        if len(self.buffer) >= self.batch_size:
            return self.flush()
        return None
    
    def flush(self):
        if not self.buffer:
            return None
        batch = self.buffer.copy()
        self.buffer.clear()
        return batch
    
    def size(self):
        return len(self.buffer)
    
    def clear(self):
        self.buffer.clear()
