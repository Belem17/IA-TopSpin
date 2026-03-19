from Model.Button import Button
from GameLogic.mechanics import BoardState

class Solve(Button):
     
    def __init__(self, image, width, height):
        super().__init__(image, width, height)
        self.onclickFunction = self.onclick
 
    def onclick(self,board):
        board.tiles = BoardState.goal_state().tiles
        print('solved')
