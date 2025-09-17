from time import sleep
import pygame

class Tela:
    def __init__(self):
        self.wall = pygame.image.load('images/wall.png')
        self.floor = pygame.image.load('images/floor.png')
        self.box = pygame.image.load('images/box.png')
        self.box_docked = pygame.image.load('images/box_docked.png')
        self.worker = pygame.image.load('images/worker.png')
        self.worker_docked = pygame.image.load('images/worker_dock.png')
        self.docker = pygame.image.load('images/dock.png')
        self.background = 255, 226, 191
        self.screen=pygame.display.set_mode((500,500))

    def print_game(self, matrix):
        self.screen.fill(self.background)
        x = 0
        y = 0
        for row in matrix:
            for char in row:
                if char == ' . ': #floor
                    self.screen.blit(self.floor,(x,y))
                elif char == ' # ': #wall
                    self.screen.blit(self.wall,(x,y))
                elif char == ' @ ': #worker on floor
                    self.screen.blit(self.worker,(x,y))
                elif char == ' * ': #dock
                    self.screen.blit(self.docker,(x,y))
                elif char == ' + ': #box on dock
                    self.screen.blit(self.box_docked,(x,y))
                elif char == ' $ ': #box
                    self.screen.blit(self.box,(x,y))
                elif char == ' ? ': #worker on dock
                    self.screen.blit(self.worker_docked,(x,y))
                x = x + 32
            x = 0
            y = y + 32
    
        pygame.display.update()

    def print_solution(self, final, reverse=False):
        solution=[]
        while final.pai:
            solution.append(final.to_str(True))
            final=final.pai
        
        if reverse:
            solution.reverse()
    
        for sol in solution:
            self.print_game(sol)
            sleep(0.1)
