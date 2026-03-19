from Model.Button import Button
import random
from GameLogic.mechanics import BoardState

class Mix(Button): 
     
    def __init__(self, image, width, height):
        super().__init__(image, width, height)
        self.onclickFunction = self.onclick
 
    def onclick(self,board):
        tiles = board.tiles.copy()
        random.shuffle(tiles)
        board.tiles = BoardState.from_list(tiles).tiles