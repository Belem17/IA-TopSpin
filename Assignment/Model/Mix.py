from Model.TextButton import TextButton
from GameLogic.mechanics import apply_mix_move

class Mix(TextButton):
    
    def __init__(self, width, height):
        super().__init__('Mix', width, height)
        self.onclickFunction = self.onclick

    def onclick(self,board):
        board.tiles = apply_mix_move(board._state).tiles