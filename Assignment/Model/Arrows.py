from Model.ImageButton import ImageButton
from GameLogic.Operators import apply_left_move, apply_right_move


class Arrows(ImageButton):

    def __init__(self, image, width, height, side):
        super().__init__(image, width, height)
        self.side = side
        self.onclickFunction = self.onclick

    def onclick(self, board):
        if self.side:
            board.tiles = apply_right_move(board._state).tiles
        else:
            board.tiles = apply_left_move(board._state).tiles
