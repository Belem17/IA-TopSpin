import pygame
from Model.ImageButton import Button
from Model.Components.Position import Position


class TextButton(Button):
    def __init__(self, text, width, height):
        super().__init__(width, height)

        self.text = text
        self.color = pygame.Color(108, 185, 160)
        self.pressedColor = pygame.Color(80, 140, 120)

    def display(self, screen):
        if self.isPressed:
            pygame.draw.rect(
                screen, self.pressedColor, self.buttonRect, border_radius=15
            )
        else:
            pygame.draw.rect(screen, self.color, self.buttonRect, border_radius=15)
        font = pygame.font.SysFont("Arial", 22)
        text_surface = font.render(self.text, True, (0, 0, 0))
        text_rect = text_surface.get_rect(center=self.buttonRect.center)
        screen.blit(text_surface, text_rect)
