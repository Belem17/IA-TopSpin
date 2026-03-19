from Model.ImageButton import ImageButton

class Slide(ImageButton):
    
    def __init__(self, image, width, height):
        self.onclickFunction = self.onclick
        super().__init__(image, width, height)

    def onclick(self,board):
        tiles_to_rotate=reversed(board.tiles[2:6])
        board.tiles[2:6]=tiles_to_rotate