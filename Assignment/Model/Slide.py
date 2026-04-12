import pygame
from Model.Button import Button
from GameLogic.Operators import apply_slide_move


class Slide(Button):

    def __init__(self, width, height):
        super().__init__(width, height)
        self.onclickFunction = self.onclick
        self.k = 4

    def onclick(self, board):
        board.tiles = apply_slide_move(board._state, self.k).tiles

    def display(self, screen):
        self.buttonRect.topleft = (self.position.x, self.position.y)
        self.buttonRect.size = (self.width, self.height)

        s = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        pygame.draw.rect(
            s, (255, 255, 0, 80), (0, 0, self.width, self.height), border_radius=10
        )
        pygame.draw.rect(
            s, (255, 255, 0, 150), (0, 0, self.width, self.height), 2, border_radius=10
        )
        screen.blit(s, (self.position.x, self.position.y))
