import pygame
import math
from Model.Components.Position import Position
from Model.Arrows import Arrows
from Model.Slide import Slide
from Model.Mix import Mix

# from Model.Solve import Solve
from GameLogic.Mechanics import BoardState, setDifficulty


class Board:
    def __init__(self, n_pieces=10):
        self.n_pieces = n_pieces
        self.board_w = 450
        self.board_h = 249
        self.dif = 3
        self.position = Position(0, 0)
        
        self.R = 70
        self.L = 185
        self.slots_offsets = []
        
        self.track_color = (108, 185, 160)
        self.piece_color = (255, 255, 255)
        self.text_color = (0, 0, 0)
        
        self.leftarrow = Arrows("./Assets/left_arrow.png", 32, 32, False)
        self.rightarrow = Arrows("./Assets/right_arrow.png", 32, 32, True)
        self.slide = Slide(self.L, 40)
        self.mix = Mix(100, 40)
        
        self.set_n_pieces(self.n_pieces)

    def generate_slots(self):
        perimeter = 2 * self.L + 2 * math.pi * self.R
        spacing = perimeter / self.n_pieces
        
        cx, cy = self.board_w / 2, self.board_h / 2
        
        # Center indices 2 to 2+(k-1) on the top straight
        center_idx = 2 + (self.slide.k - 1) / 2
        offset = (center_idx * spacing) - (self.L / 2)
        
        self.slots_offsets = []
        for i in range(self.n_pieces):
            dist = (i * spacing - offset) % perimeter
            
            if dist < self.L:
                x = cx - self.L / 2 + dist
                y = cy - self.R
            elif dist < self.L + math.pi * self.R:
                theta = (dist - self.L) / self.R - math.pi / 2
                x = cx + self.L / 2 + self.R * math.cos(theta)
                y = cy + self.R * math.sin(theta)
            elif dist < 2 * self.L + math.pi * self.R:
                x = cx + self.L / 2 - (dist - (self.L + math.pi * self.R))
                y = cy + self.R
            else:
                theta = (dist - (2 * self.L + math.pi * self.R)) / self.R + math.pi / 2
                x = cx - self.L / 2 + self.R * math.cos(theta)
                y = cy + self.R * math.sin(theta)
                
            self.slots_offsets.append((x, y))

    def set_difficulty(self, dif):
        self.dif = dif
        self._state = setDifficulty(BoardState.goal_state(self.n_pieces), self.dif)

    def set_n_pieces(self, n):
        self.n_pieces = n
        # Dynamic slide length: k = n/5 (at least 2)
        self.slide.k = max(2, int(n / 5))
        
        self._state = setDifficulty(BoardState.goal_state(self.n_pieces), self.dif)
        self.piece_radius = max(10, min(18, int(self.R * math.pi / self.n_pieces * 0.9)))
        self.font = pygame.font.SysFont("Arial", max(14, int(self.piece_radius * 1.2)), bold=True)
        
        # Recalculate slide width to cover k pieces exactly
        perimeter = 2 * self.L + 2 * math.pi * self.R
        spacing = perimeter / self.n_pieces
        self.slide.width = spacing * (self.slide.k - 1) + self.piece_radius * 2.5
        
        self.generate_slots()

    @property
    def tiles(self):
        return self._state.copy_to_list()

    @tiles.setter
    def tiles(self, value):
        if isinstance(value, list):
            self._state = BoardState.from_list(value)
        else:
            self._state = BoardState.from_list(list(value))

    def display(self, screen):
        screen.fill((0, 0, 0))
        cx, cy = self.position.x + self.board_w / 2, self.position.y + self.board_h / 2
        
        # Outer track
        pygame.draw.circle(screen, self.track_color, (int(cx - self.L / 2), int(cy)), self.R + 30)
        pygame.draw.circle(screen, self.track_color, (int(cx + self.L / 2), int(cy)), self.R + 30)
        pygame.draw.rect(screen, self.track_color, (int(cx - self.L / 2), int(cy - self.R - 30), int(self.L), int(2 * self.R + 60)))
        
        # Inner track cutout
        pygame.draw.circle(screen, (0, 0, 0), (int(cx - self.L / 2), int(cy)), self.R - 30)
        pygame.draw.circle(screen, (0, 0, 0), (int(cx + self.L / 2), int(cy)), self.R - 30)
        pygame.draw.rect(screen, (0, 0, 0), (int(cx - self.L / 2), int(cy - self.R + 30), int(self.L), int(2 * self.R - 60)))

        # Draw the Slide highlight
        self.slide.display(screen)
        
        self.leftarrow.display(screen)
        self.rightarrow.display(screen)
        self.mix.display(screen)
        
        for i, (offset_x, offset_y) in zip(self.tiles, self.slots_offsets):
            actual_x = self.position.x + offset_x
            actual_y = self.position.y + offset_y
            
            # Piece circle
            pygame.draw.circle(screen, self.piece_color, (int(actual_x), int(actual_y)), self.piece_radius)
            pygame.draw.circle(screen, (150, 150, 150), (int(actual_x), int(actual_y)), self.piece_radius, 2)
            
            text = self.font.render(i, True, self.text_color)
            text_rect = text.get_rect(center=(int(actual_x), int(actual_y)))
            screen.blit(text, text_rect)

    def process(self):
        self.leftarrow.process(self)
        self.rightarrow.process(self)
        self.slide.process(self)
        self.mix.process(self)

    def update(self, screen):
        sw, sh = screen.get_size()
        x = (sw - self.board_w) // 2
        y = (sh - self.board_h) // 2
        
        self.position.x = x
        self.position.y = y
        
        cx, cy = x + self.board_w // 2, y + self.board_h // 2
        
        self.leftarrow.position.x = cx - self.L / 2 - self.R - 75
        self.leftarrow.position.y = cy - self.leftarrow.height // 2
        
        self.rightarrow.position.x = cx + self.L / 2 + self.R + 50
        self.rightarrow.position.y = cy - self.rightarrow.height // 2
        
        self.slide.position.x = cx - self.slide.width / 2
        self.slide.position.y = cy - self.R - self.slide.height // 2
        
        self.mix.position.x = cx - self.mix.width // 2
        self.mix.position.y = cy + self.R + 50

    def get_state(self):
        return self._state

    def set_state(self, state):
        if isinstance(state, BoardState):
            self._state = state
        else:
            self._state = BoardState.from_list(list(state))
