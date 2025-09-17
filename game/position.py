from game.moviment import Moviment

class Position:
    def __init__(self, x, y):
        self.x=x
        self.y=y

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y
        
    def __add__(self, other):
        x = self.x + other.x
        y = self.y + other.y
        return Position(x, y)
    
    def __str__(self):
        return '('+ str(self.x) + ', ' + str(self.y) + ')'
    
    def __hash__(self):
        return hash((self.x, self.y))
    
    def double(self):
        return Position(self.x * 2, self.y * 2)
    
    def tela(self):
        return (self.x * 32, self.y * 32)
    
    @staticmethod
    def moves(direction):
        directions =  {
            'L': Position(-1, 0),
            'R': Position(1, 0),
            'D': Position(0, -1),
            'U': Position(0, 1),
        }
        return directions[direction]
