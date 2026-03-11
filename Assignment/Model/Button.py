import pygame
from Model.Components.Position import Position

class Button:
    def __init__(self, image, width, height):
        self.position = Position(0, 0)
        self.width = width
        self.height = height
        self.image = pygame.image.load(image)
        self.onclickFunction = self.onclick
        self.buttonRect = pygame.Rect(self.position.x, self.position.y, self.width, self.height)
        self.alreadyPressed = False

    def process(self):
        mousePos = pygame.mouse.get_pos()
        self.buttonRect.topleft = (self.position.x, self.position.y)
        if self.buttonRect.collidepoint(mousePos):
            if pygame.mouse.get_pressed(num_buttons=3)[0]:
                if not self.alreadyPressed:
                    self.alreadyPressed = True
                    self.onclickFunction()
            else:
                self.alreadyPressed = False

    def display(self, screen):
        self.buttonRect.topleft = (self.position.x, self.position.y)
        screen.blit(self.image, (self.position.x, self.position.y))

    def onclick(self):
        print('this worked')