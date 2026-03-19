import pygame
from Model.Components.Position import Position

class Button:
    def __init__(self, image, width, height):
        self.position = Position(0, 0)
        self.width = width
        self.height = height
        self.image = pygame.image.load(image)
        self.buttonRect = pygame.Rect(self.position.x, self.position.y, self.width, self.height)
        self.alreadyPressed = False
        self.onclickFunction = None

    def process(self,board):
        mousePos = pygame.mouse.get_pos()
        self.buttonRect.topleft = (self.position.x, self.position.y)
        if self.buttonRect.collidepoint(mousePos):
            if pygame.mouse.get_pressed(num_buttons=3)[0]:
                if not self.alreadyPressed:
                    self.alreadyPressed = True
                    result = self.onclickFunction(board)
                    return result
            else:
                self.alreadyPressed = False
        return None

    def display(self, screen):
        self.buttonRect.topleft = (self.position.x, self.position.y)
        screen.blit(self.image, (self.position.x, self.position.y))

  