from Model.TextButton import TextButton

class Solve(TextButton):
    
    def __init__(self, width, height):
        self.onclickFunction = self.onclick
        super().__init__('Solve', width, height)

    def onclick(self,board):
        print('solved')
