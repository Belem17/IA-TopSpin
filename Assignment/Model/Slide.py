from Model.ImageButton import ImageButton
from GameLogic.Mechanics import apply_slide_move


class Slide(ImageButton):

    def __init__(self, image, width, height):
        super().__init__(image, width, height)
        self.onclickFunction = self.onclick

    def onclick(self, board):
        board.tiles = apply_slide_move(board._state, 4).tiles
