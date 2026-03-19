from Model.Button import Button
from GameLogic.mechanics import apply_mix_move

class Mix(Button): 
     
    def __init__(self, image, width, height):
        super().__init__(image, width, height)
        self.onclickFunction = self.onclick
 
    def onclick(self,board):
        board.tiles = apply_mix_move(board._state).tiles