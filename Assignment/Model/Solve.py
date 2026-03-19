from Model.TextButton import TextButton
from GameLogic.mechanics import BoardState

class Solve(TextButton):
    
    def __init__(self, width, height):
        self.onclickFunction = self.onclick
        super().__init__('Solve', width, height)
 
    def onclick(self,board):
        board.tiles = BoardState.goal_state().tiles
        print('solved')
