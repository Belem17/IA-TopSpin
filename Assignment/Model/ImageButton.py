import pygame
from Model.Button import Button
from Model.Components.Position import Position

class ImageButton(Button):
    def __init__(self, image, width, height):
        super().__init__(width, height)
        self.image = pygame.image.load(image)

    def display(self, screen):
        self.buttonRect.topleft = (self.position.x, self.position.y)
        screen.blit(self.image, (self.position.x, self.position.y))

  