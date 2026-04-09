import pygame
from Model.Board import Board
from View.Menu import Menu


class Game:

    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Top Spin")
        self.width, self.height = 960, 720
        self.screen = pygame.display.set_mode(
            (self.width, self.height), pygame.RESIZABLE
        )
        self.clock = pygame.time.Clock()
        self.board = Board(n_pieces=10)
        self.menu = Menu(self.start_game)
        self.state = "MENU"

    def start_game(self):
        self.state = "GAME"

    def start(self):
        while True:
            self.width, self.height = self.screen.get_size()
            for event in pygame.event.get():
                if event.type == pygame.VIDEORESIZE:
                    width, height = event.size
                    if width < 960:
                        width = 960
                    if height < 720:
                        height = 720
                    screen = pygame.display.set_mode((width,height), pygame.RESIZABLE)
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        if self.state == "MENU":
                            pygame.quit()
                            return
                        else:
                            self.board.reset()
                            self.state = "MENU"

            self.screen.fill((0, 0, 0))
            
            if self.state == "MENU":
                self.menu.display(self.screen, self.board)
                self.menu.process(self.board)
            elif self.state == "GAME":
                self.board.update(self.screen)
                self.board.display(self.screen)
                self.board.process()
                
            pygame.display.update()
            self.clock.tick(60)


Game().start()
