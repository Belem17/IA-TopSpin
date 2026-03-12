import pygame
from Model.Components.Position import Position
class Board:
    def __init__(self):
        self.width=450
        self.height=249
        self.image=pygame.image.load('./Assets/Board.png')
        self.position= Position(95,116)
        self.slots_offsets = [
          (64.5, 74.5),(100,60), (145.5,54),(192,54),(240,54),(284,54)
          ,(330,60),(366,74.5)
        ]

        
        self.font = pygame.font.SysFont('Arial', 32)
        self.color=(255, 0, 0)



    def display(self,screen):
        screen.blit(self.image,(self.position.x,self.position.y))
        for offset_x, offset_y in self.slots_offsets:
            text = self.font.render('1', True, self.color)
            actual_x = self.position.x + offset_x
            actual_y = self.position.y + offset_y
            screen.blit(text, (actual_x, actual_y))

    