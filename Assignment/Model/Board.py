import pygame
import math
from Model.Components.Position import Position
from Model.Arrows import Arrows
from Model.Slide import Slide
from Model.Mix import Mix
from Model.Solve import SolveButton
from Model.Hint import HintButton
from Model.Dropdown import Dropdown
from GameLogic.Operators import BoardState, setDifficulty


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

        self.algorithm_dropdown = Dropdown(
            [
                "BFS",
                "DFS",
                "UCS",
                "A* (Hamming)",
                "A* (Manhattan)",
                "WA* (Hamming)",
                "WA* (Manhattan)",
                "Iterative Deepening",
                "Best First Choice(Hamming)",
                "Best First Choice(Manhattan)",
            ],
            350,
            40,
        )
        self.maxDepth_dropdown = Dropdown(["5", "10", "15", "20", "25", "35"], 80, 40)
        self.solve_button = SolveButton(100, 40)
        self.hint_button = HintButton(100, 40)

        self.solution_path = []
        self.hint_path = []
        self.hint_move = None
        self.is_calculating_hint = False
        self.last_update_time = 0
        self.is_won = False

        self.set_n_pieces(self.n_pieces)

    def generate_slots(self):
        # We map pieces onto a 1D perimeter and then project them to 2D
        # coordinates to keep them evenly spaced along the stadium-shaped track
        perimeter = 2 * self.L + 2 * math.pi * self.R
        spacing = perimeter / self.n_pieces

        cx, cy = self.board_w / 2, self.board_h / 2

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
        self.is_won = False

    def set_n_pieces(self, n):
        self.n_pieces = n
        self.slide.k = max(2, int(n / 5))

        self._state = setDifficulty(BoardState.goal_state(self.n_pieces), self.dif)
        self.piece_radius = max(
            10, min(18, int(self.R * math.pi / self.n_pieces * 0.9))
        )
        self.font = pygame.font.SysFont(
            "Arial", max(14, int(self.piece_radius * 1.2)), bold=True
        )

        perimeter = 2 * self.L + 2 * math.pi * self.R
        spacing = perimeter / self.n_pieces
        self.slide.width = spacing * (self.slide.k - 1) + self.piece_radius * 2.5

        self.generate_slots()
        self.solution_path = []
        self.is_won = False

    @property
    def tiles(self):
        return self._state.copy_to_list()

    @tiles.setter
    def tiles(self, value):
        self.hint_move = None
        if isinstance(value, list):
            self._state = BoardState.from_list(value)
        else:
            self._state = BoardState.from_list(list(value))

    def display(self, screen):
        screen.fill((0, 0, 0))
        cx, cy = self.position.x + self.board_w / 2, self.position.y + self.board_h / 2

        pygame.draw.circle(
            screen, self.track_color, (int(cx - self.L / 2), int(cy)), self.R + 30
        )
        pygame.draw.circle(
            screen, self.track_color, (int(cx + self.L / 2), int(cy)), self.R + 30
        )
        pygame.draw.rect(
            screen,
            self.track_color,
            (
                int(cx - self.L / 2),
                int(cy - self.R - 30),
                int(self.L),
                int(2 * self.R + 60),
            ),
        )

        pygame.draw.circle(
            screen, (0, 0, 0), (int(cx - self.L / 2), int(cy)), self.R - 30
        )
        pygame.draw.circle(
            screen, (0, 0, 0), (int(cx + self.L / 2), int(cy)), self.R - 30
        )
        pygame.draw.rect(
            screen,
            (0, 0, 0),
            (
                int(cx - self.L / 2),
                int(cy - self.R + 30),
                int(self.L),
                int(2 * self.R - 60),
            ),
        )

        for idx, color, label in [
            (0, (0, 255, 0), "1"),
            (-1, (255, 0, 0), str(self.n_pieces)),
        ]:
            off_x, off_y = self.slots_offsets[idx]
            pygame.draw.circle(
                screen,
                color,
                (int(self.position.x + off_x), int(self.position.y + off_y)),
                self.piece_radius + 5,
                2,
            )
            lbl_font = pygame.font.SysFont("Arial", 12, bold=True)
            lbl_text = lbl_font.render(label, True, color)
            screen.blit(
                lbl_text,
                (
                    int(self.position.x + off_x - 5),
                    int(self.position.y + off_y - self.piece_radius - 20),
                ),
            )

        self.slide.display(screen)

        self.leftarrow.display(screen)
        self.rightarrow.display(screen)
        self.mix.display(screen)
        self.solve_button.display(screen)
        self.hint_button.display(screen)

        if self.hint_move == "left":
            pygame.draw.rect(
                screen, (0, 255, 0), self.leftarrow.buttonRect, 3, border_radius=5
            )
        elif self.hint_move == "right":
            pygame.draw.rect(
                screen, (0, 255, 0), self.rightarrow.buttonRect, 3, border_radius=5
            )
        elif self.hint_move == "slide":
            pygame.draw.rect(
                screen, (0, 255, 0), self.slide.buttonRect, 3, border_radius=10
            )

        label_font = pygame.font.SysFont("Arial", 16, bold=True)
        label_color = (200, 200, 200)

        algorithm_label = label_font.render("ALGORITHM", True, label_color)
        algorithm_label_rect = algorithm_label.get_rect(
            center=(
                self.algorithm_dropdown.position.x + self.algorithm_dropdown.width // 2,
                self.algorithm_dropdown.position.y - 15,
            )
        )
        screen.blit(algorithm_label, algorithm_label_rect)
        self.algorithm_dropdown.display(screen)

        if self.algorithm_dropdown.get_selected_option() == "Iterative Deepening":
            max_depth_label = label_font.render("MAX DEPTH", True, label_color)
            max_depth_label_rect = max_depth_label.get_rect(
                center=(
                    self.maxDepth_dropdown.position.x
                    + self.maxDepth_dropdown.width // 2,
                    self.maxDepth_dropdown.position.y - 15,
                )
            )
            screen.blit(max_depth_label, max_depth_label_rect)
            self.maxDepth_dropdown.display(screen)
        for i, (offset_x, offset_y) in zip(self.tiles, self.slots_offsets):
            actual_x = self.position.x + offset_x
            actual_y = self.position.y + offset_y

            pygame.draw.circle(
                screen,
                self.piece_color,
                (int(actual_x), int(actual_y)),
                self.piece_radius,
            )
            pygame.draw.circle(
                screen,
                (150, 150, 150),
                (int(actual_x), int(actual_y)),
                self.piece_radius,
                2,
            )

            text = self.font.render(i, True, self.text_color)
            text_rect = text.get_rect(center=(int(actual_x), int(actual_y)))
            screen.blit(text, text_rect)

        if self.is_won:
            win_font = pygame.font.SysFont("Arial", 40, bold=True)
            win_text = win_font.render("PUZZLE SOLVED!", True, (0, 255, 0))
            win_rect = win_text.get_rect(center=(cx, cy))
            overlay = pygame.Surface(
                (screen.get_width(), screen.get_height()), pygame.SRCALPHA
            )
            overlay.fill((0, 0, 0, 150))
            screen.blit(overlay, (0, 0))
            screen.blit(win_text, win_rect)

        if self.is_calculating_hint:
            calc_font = pygame.font.SysFont("Arial", 20, bold=True)
            calc_text = calc_font.render("Calculating best move...", True, (200, 200, 200))
            calc_rect = calc_text.get_rect(
                center=(
                    self.hint_button.position.x - 130,
                    self.hint_button.position.y + self.hint_button.height // 2,
                )
            )
            screen.blit(calc_text, calc_rect)

    def process(self):
        if self.is_won:
            return

        if self.solution_path:
            current_time = pygame.time.get_ticks()
            if current_time - self.last_update_time > 200:
                next_state = self.solution_path.pop(0)
                self.set_state(next_state)
                self.last_update_time = current_time
                if not self.solution_path and self._state == BoardState.goal_state(
                    self.n_pieces
                ):
                    self.is_won = True
            return

        self.leftarrow.process(self)
        self.rightarrow.process(self)
        self.slide.process(self)
        self.mix.process(self)
        self.solve_button.process(self)
        self.hint_button.process(self)
        self.algorithm_dropdown.process(self)
        if self.algorithm_dropdown.get_selected_option() == "Iterative Deepening":
            self.maxDepth_dropdown.process(self)

        if self._state == BoardState.goal_state(self.n_pieces):
            self.is_won = True

    def update(self, screen):
        sw, sh = screen.get_size()
        x = (sw - self.board_w) // 2
        y = (sh - self.board_h) // 2

        self.position.x = x
        self.position.y = y

        cx, cy = x + self.board_w // 2, y + self.board_h // 2

        self.leftarrow.position.x = cx - self.L / 2 - self.R - 60
        self.leftarrow.position.y = cy - self.leftarrow.height // 2

        self.rightarrow.position.x = cx + self.L / 2 + self.R + 30
        self.rightarrow.position.y = cy - self.rightarrow.height // 2

        self.slide.position.x = cx - self.slide.width / 2
        self.slide.position.y = cy - self.R - self.slide.height // 2

        self.mix.position.x = cx - self.mix.width // 2 - 240
        self.mix.position.y = cy + self.R + 80

        self.algorithm_dropdown.position.x = cx - self.algorithm_dropdown.width // 2
        self.algorithm_dropdown.position.y = cy + self.R + 80

        if self.algorithm_dropdown.get_selected_option() == "Iterative Deepening":
            self.maxDepth_dropdown.position.x = (
                cx - self.maxDepth_dropdown.width // 2 + 400
            )
            self.maxDepth_dropdown.position.y = cy + self.R + 80

        self.solve_button.position.x = cx + self.solve_button.width // 2 + 140
        self.solve_button.position.y = cy + self.R + 80

        self.hint_button.position.x = cx + self.hint_button.width // 2 + 140
        self.hint_button.position.y = cy + self.R + 140

    def reset(self):
        self.solution_path = []
        self.hint_move = None
        self.is_won = False
        self.last_update_time = 0

    def get_state(self):
        return self._state

    def set_state(self, state):
        self.hint_move = None
        if isinstance(state, BoardState):
            self._state = state
        else:
            self._state = BoardState.from_list(list(state))
