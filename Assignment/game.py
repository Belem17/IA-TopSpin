import pygame
from Model.Board import Board
from View.Menu import Menu


class Game:

    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Top Spin")
        self.width, self.height = 640, 480
        self.screen = pygame.display.set_mode(
            (self.width, self.height), pygame.RESIZABLE
        )
        self.clock = pygame.time.Clock()
        self.board = Board()
        self.menu = Menu(self.run)

    def run(self):
        while True:
            self.width, self.height = self.screen.get_size()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.event.post(event)
                    return
            self.board.update(self.screen)
            self.board.display(self.screen)
            self.board.process()
            pygame.display.update()
            self.clock.tick(60)

    def start(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return

            self.screen.fill((0, 0, 0))
            self.menu.display(self.screen)
            self.menu.process(self.board)
            pygame.display.update()
            self.clock.tick(60)


Game().start()
