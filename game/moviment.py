class Moviment:
    def __init__(self, position, direction):
        self.position=position
        self.direction=direction
    
    def __str__(self):
        return f'{self.direction}'