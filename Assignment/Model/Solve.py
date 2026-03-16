from Model.Button import Button

class Solve(Button):
    
    def __init__(self, image, width, height):
        self.onclickFunction = self.onclick
        super().__init__(image, width, height)

    def onclick(self,board):
        print('solved')
