from Model.TextButton import TextButton
import pygame


class Menu:
    def __init__(self, start_game_callback):
        self.start_game = start_game_callback
        
        self.Easy = TextButton("Easy", 120, 50)
        self.Easy.onclickFunction = self.set_easy
        
        self.Medium = TextButton("Medium", 120, 50)
        self.Medium.onclickFunction = self.set_medium
        
        self.Difficult = TextButton("Hard", 120, 50)
        self.Difficult.onclickFunction = self.set_hard
        
        self.DecPieces = TextButton("-", 50, 50)
        self.DecPieces.onclickFunction = lambda board: board.set_n_pieces(max(4, board.n_pieces - 1))
        
        self.IncPieces = TextButton("+", 50, 50)
        self.IncPieces.onclickFunction = lambda board: board.set_n_pieces(min(50, board.n_pieces + 1))
        
        self.Quit = TextButton("Exit", 120, 50)
        self.Quit.onclickFunction = lambda board: pygame.event.post(
            pygame.event.Event(pygame.QUIT)
        )
        self.font = pygame.font.SysFont("Arial", 28, bold=True)

    def set_easy(self, board):
        board.set_difficulty(1)
        self.start_game()

    def set_medium(self, board):
        board.set_difficulty(2)
        self.start_game()

    def set_hard(self, board):
        board.set_difficulty(3)
        self.start_game()

    def display(self, screen, board):
        center_x = screen.get_width() // 2
        
        self.Easy.position.x = center_x - 200
        self.Easy.position.y = 150
        
        self.Medium.position.x = center_x - 60
        self.Medium.position.y = 150
        
        self.Difficult.position.x = center_x + 80
        self.Difficult.position.y = 150
        
        self.DecPieces.position.x = center_x - 85
        self.DecPieces.position.y = 250
        
        self.IncPieces.position.x = center_x + 35
        self.IncPieces.position.y = 250
        
        self.Quit.position.x = center_x - 60
        self.Quit.position.y = 350

        self.Easy.display(screen)
        self.Medium.display(screen)
        self.Difficult.display(screen)
        self.DecPieces.display(screen)
        self.IncPieces.display(screen)
        self.Quit.display(screen)
        
        self.display_extra(screen, board)

    def process(self, board):
        self.Easy.process(board)
        self.Medium.process(board)
        self.Difficult.process(board)
        self.DecPieces.process(board)
        self.IncPieces.process(board)
        self.Quit.process(board)

    def display_extra(self, screen, board):
        center_x = screen.get_width() // 2
  
        title_font = pygame.font.SysFont("Arial", 48, bold=True)
        title = title_font.render("TOP SPIN", True, (108, 185, 160))
        title_rect = title.get_rect(center=(center_x, 70))
        screen.blit(title, title_rect)
        
        text = self.font.render(f"{board.n_pieces}", True, (255, 255, 255))
        text_rect = text.get_rect(center=(center_x, 275))
        screen.blit(text, text_rect)
        
        label_font = pygame.font.SysFont("Arial", 20)
        label = label_font.render("Number of Pieces", True, (200, 200, 200))
        label_rect = label.get_rect(center=(center_x, 230))
        screen.blit(label, label_rect)
