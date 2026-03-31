import pygame
from Model.Components.Position import Position
from Model.Arrows import Arrows
from Model.Slide import Slide
from Model.Mix import Mix

# from Model.Solve import Solve
from GameLogic.Mechanics import BoardState, setDifficulty


class Board:
    def __init__(self):
        self.width = 450
        self.height = 249
        self.dif = 3
        self.image = pygame.image.load("./Assets/Board.png")
        self.position = Position(95, 116)
        self.slots_offsets = [
            (62, 80),
            (95, 65),
            (140, 60),
            (185, 60),
            (230, 60),
            (280, 60),
            (325, 62),
            (365, 75),
            (375, 115),
            (375, 155),
            (365, 190),
            (330, 200),
            (280, 200),
            (235, 200),
            (190, 200),
            (145, 200),
            (100, 200),
            (65, 190),
            (50, 155),
            (50, 115),
        ]
        self.leftarrow = Arrows("./Assets/left_arrow.png", 27, 27, False)
        self.rightarrow = Arrows("./Assets/right_arrow.png", 27, 27, True)
        self.slide = Slide("./Assets/slide.png", 185, 150)
        self.font = pygame.font.SysFont("Arial", 22)
        self.color = (0, 0, 0)
        self.mix = Mix(100, 50)
        # self.solve=Solve(100,50)
        self._state = setDifficulty(BoardState.goal_state(20), self.dif)

    def set_difficulty(self, dif):
        self.dif = dif
        self._state = setDifficulty(BoardState.goal_state(20), self.dif)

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
        screen.blit(self.image, (self.position.x, self.position.y))
        self.slide.display(screen)
        self.leftarrow.display(screen)
        self.rightarrow.display(screen)
        self.mix.display(screen)
        # self.solve.display(screen)
        for i, (offset_x, offset_y) in zip(self.tiles, self.slots_offsets):
            text = self.font.render(i, True, self.color)
            actual_x = self.position.x + offset_x
            actual_y = self.position.y + offset_y
            screen.blit(text, (actual_x, actual_y))

    def process(self):
        self.leftarrow.process(self)
        self.rightarrow.process(self)
        self.slide.process(self)
        self.mix.process(self)
        # self.solve.process(self)

    def update(self, screen):
        x = (screen.width - self.width) // 2
        y = (screen.height - self.height) // 2
        arrow_x = x - self.leftarrow.width + 120
        r_arrow_x = x - self.leftarrow.width + self.width - 80
        arrow_y = y + (self.height - self.leftarrow.height) // 2 + 25
        slide_x = x + (self.width - self.slide.width) // 2
        slide_y = y + (self.height - self.slide.height) // 2 - 44
        button_y = y - (self.height) // 2 + 400
        mix_x = x + self.width // 2 - 150
        if x != self.position.x or y != self.position.y:
            self.position.x = x
            self.position.y = y
            self.leftarrow.position.x = arrow_x
            self.leftarrow.position.y = arrow_y
            self.rightarrow.position.x = r_arrow_x
            self.rightarrow.position.y = arrow_y
            self.slide.position.x = slide_x
            self.slide.position.y = slide_y
            self.mix.position.y = button_y
            self.mix.position.x = mix_x
            # self.solve.position.y=button_y
            # self.solve.position.x=mix_x+150

    def get_state(self):
        return self._state

    def set_state(self, state):
        if isinstance(state, BoardState):
            self._state = state
        else:
            self._state = BoardState.from_list(list(state))
