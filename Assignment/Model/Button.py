import pygame
from Model.Components.Position import Position


class Button:
    def __init__(self, width, height, onclickFunction=None):
        self.position = Position(0, 0)
        self.width = width
        self.height = height
        self.buttonRect = pygame.Rect(
            self.position.x, self.position.y, self.width, self.height
        )
        self.isPressed = False
        self.onclickFunction = onclickFunction

    def process(self, board):
        mousePos = pygame.mouse.get_pos()
        self.buttonRect.topleft = (self.position.x, self.position.y)
        self.buttonRect.size = (self.width, self.height)
        if self.buttonRect.collidepoint(mousePos):
            if pygame.mouse.get_pressed(num_buttons=3)[0]:
                if not self.isPressed:
                    self.isPressed = True
                    result = self.onclickFunction(board)
                    return result
            else:
                self.isPressed = False
        return None
