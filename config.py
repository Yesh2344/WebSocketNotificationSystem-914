import os

# was easier to read this way
class Config:
    def __init__(self):
        self.host = os.getenv('HOST', 'localhost')
        self.port = int(os.getenv('PORT', 8000))

    def __str__(self):
        return f'Host: {self.host}, Port: {self.port}'