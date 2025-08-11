class TaskService:
    def __init__(self):
        self.welcome_phrase = 'Hello World!'

    def hello_world(self):
        return {'message': self.welcome_phrase}
