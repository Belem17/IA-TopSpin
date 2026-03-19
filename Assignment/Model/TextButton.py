import pygame
from Model.Components.Position import Position

class TextButton():
    def __init__(self, text, width, height):
        self.position = Position(0, 0)
        self.width = width
        self.height = height
        self.buttonRect = pygame.Rect(self.position.x, self.position.y, self.width, self.height)
        self.text = text
        self.color = pygame.Color(108, 185, 160)
        self.pressedColor = pygame.Color(80, 140, 120)
        self.alreadyPressed = False

    def process(self,board):
        mousePos = pygame.mouse.get_pos()
        self.buttonRect.topleft = (self.position.x, self.position.y)
        if self.buttonRect.collidepoint(mousePos):
            if pygame.mouse.get_pressed(num_buttons=3)[0]:
                if not self.alreadyPressed:
                    self.alreadyPressed = True
                    self.onclickFunction(board)
            else:
                self.alreadyPressed = False

    def display(self, screen):
        if (self.alreadyPressed):
            pygame.draw.rect(screen, self.pressedColor, self.buttonRect)
        else: 
            pygame.draw.rect(screen, self.color, self.buttonRect)
        font = pygame.font.SysFont('Arial', 22)
        text_surface = font.render(self.text, True, (0, 0, 0))
        text_rect = text_surface.get_rect(center=self.buttonRect.center)
        screen.blit(text_surface, text_rect)
  