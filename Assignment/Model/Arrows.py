from Model.Button import Button


class Arrows(Button):

    def __init__(self, image, width, height,side):
        self.side=side
        self.onclickFunction = self.onclick
        super().__init__(image, width, height)

    def onclick(self):
        if self.side == 'left':
            print('Left arrow clicked')
        elif self.side == 'right':
            print('Right arrow clicked')