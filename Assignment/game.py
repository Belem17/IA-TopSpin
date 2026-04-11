import sys
import pygame
from Model.Board import Board
from View.Menu import Menu
from Controller.Boardstate import BoardState


class Game:

    def __init__(self, initial_state_file=None):
        pygame.init()
        pygame.display.set_caption("Top Spin")
        self.width, self.height = 960, 960
        self.screen = pygame.display.set_mode(
            (self.width, self.height), pygame.RESIZABLE
        )
        self.clock = pygame.time.Clock()
        
        if initial_state_file:
            self.board = self.load_board_from_file(initial_state_file)
            self.state = "GAME"
        else:
            self.board = Board(n_pieces=10)
            self.menu = Menu(self.start_game)
            self.state = "MENU"
            
    def load_board_from_file(self, filename):
        try:
            with open(filename, 'r') as f:
                content = f.read().strip()
            
            tiles = content.split()
            n_pieces = len(tiles)
            if n_pieces not in [5, 10, 15, 20]:
                raise ValueError(f"Board size {n_pieces} is not supported. Only 5, 10, 15, or 20 are supported.")
            
            expected_numbers = [str(i) for i in range(1, n_pieces + 1)]
            if sorted(tiles) != sorted(expected_numbers):
                raise ValueError(f"Invalid board state. Tiles must be numbers 1 through {n_pieces} without duplicates.")
            
            board = Board(n_pieces=n_pieces)
            
            board.tiles = tiles
            
            return board
        except Exception as e:
            print(f"Error loading board from file: {e}")
            print("Falling back to default board...")
            return Board(n_pieces=10)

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
                    if height < 960:
                        height = 960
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


if __name__ == "__main__":
    initial_state_file = None
    if len(sys.argv) > 1:
        initial_state_file = sys.argv[1]
    
    game = Game(initial_state_file)
    game.start()
