from Model.TextButton import TextButton
import pygame


class Menu:
    def __init__(self, start):
        self.start = TextButton("Start", 100, 50)
        self.start.onclickFunction = lambda board: start()
        self.Easy = TextButton("Easy", 100, 50)
        self.Difficult = TextButton("Hard", 100, 50)
        self.Medium = TextButton("Medium", 100, 50)
        self.Quit = TextButton("Exit", 100, 50)
        self.Quit.onclickFunction = lambda board: pygame.event.post(
            pygame.event.Event(pygame.QUIT)
        )

    def display(self, screen):
        self.start.position.x = 270
        self.start.position.y = 50
        self.Easy.position.x = 100
        self.Easy.position.y = 120
        self.Medium.position.x = 270
        self.Medium.position.y = 120
        self.Difficult.position.x = 440
        self.Difficult.position.y = 120
        self.Quit.position.x = 270
        self.Quit.position.y = 190

        self.start.display(screen)
        self.Easy.display(screen)
        self.Difficult.display(screen)
        self.Medium.display(screen)
        self.Quit.display(screen)

    def process(self):
        self.start.process(None)
        self.Easy.process(None)
        self.Medium.process(None)
        self.Difficult.process(None)
        self.Quit.process(None)
