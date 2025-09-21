class BaseGenerator:
    def __init__(self, config):
        self.config = config

    def generate(self):
        raise NotImplementedError("Subclasses should implement this method.")