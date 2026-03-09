import pygame
from Model.Components.Position import Position

class Board:
    def __init__(self):
        self.width=450
        self.height=249
        self.image=pygame.image.load('IA-TopSpin/Assignment/Assets/Board.png')
        self.position= Position(95,116)
    
    def display(self,screen):
        screen.blit(self.image,(self.position.x,self.position.y))
    