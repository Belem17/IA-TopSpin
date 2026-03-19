from Model.Button import Button
from GameLogic.mechanics import apply_slide_move

class Slide(Button):
     
    def __init__(self, image, width, height):
        super().__init__(image, width, height)
        self.onclickFunction = self.onclick

    def onclick(self,board):
        board.tiles = apply_slide_move(board._state).tiles