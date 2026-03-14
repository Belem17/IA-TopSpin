from Model.Button import Button


class Arrows(Button):

    def __init__(self, image, width, height,side):
        self.side=side
        self.onclickFunction = self.onclick
        super().__init__(image, width, height)

    def onclick(self,board):
        if self.side:
            self.right(board)
            print('Right arrow clicked')
           
        else:
            self.left(board)
            print('Left arrow clicked')

    def left(self, board):
        board.tiles[:]= board.tiles[1:]+board.tiles[:1]
    def right(self,board):
        board.tiles[:] = board.tiles[-1:] + board.tiles[:-1]