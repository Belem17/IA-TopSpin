from Model.Button import Button
import random
class Mix(Button):
    
    def __init__(self, image, width, height):
        self.onclickFunction = self.onclick
        super().__init__(image, width, height)

    def onclick(self,board):
        random.shuffle(board.tiles)