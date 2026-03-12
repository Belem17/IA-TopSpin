from Model.Button import Button

class Slide(Button):
    
    def __init__(self, image, width, height):
        self.onclickFunction = self.onclick
        super().__init__(image, width, height)

    def onclick(self):
        print('Slide button clicked')