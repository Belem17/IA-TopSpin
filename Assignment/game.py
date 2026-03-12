import pygame
from Model.Board import Board
from Model.Arrows import Arrows
from Model.Slide import Slide


class Game:
 
    def __init__(self):
        pygame.init()
        pygame.display.set_caption('Top Spin')
        self.width, self.height = 640, 480
        self.screen=pygame.display.set_mode((self.width,self.height),pygame.RESIZABLE)
        self.clock=pygame.time.Clock()
        self.board=Board()
        self.leftarrow=Arrows('./Assets/left_arrow.png',27,27,False)
        self.rightarrow=Arrows('./Assets/right_arrow.png',27,27,True)
        self.slide=Slide('./Assets/slide.png',185,150)
    def run(self):
        while True:
            self.width,self.height=self.screen.get_size()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()

            x = (self.width- self.board.width) // 2
            y = (self.height - self.board.height) // 2
            arrow_x = x - self.leftarrow.width +120
            r_arrow_x= x - self.leftarrow.width +self.board.width - 80
            arrow_y = y + (self.board.height - self.leftarrow.height) // 2 + 25
            slide_x= x + (self.board.width - self.slide.width) // 2
            slide_y= y + (self.board.height - self.slide.height) // 2 -40
            if(x != self.board.position.x or y != self.board.position.y):
                self.board.position.x = x
                self.board.position.y = y
                self.leftarrow.position.x=arrow_x
                self.leftarrow.position.y=arrow_y
                self.rightarrow.position.x=r_arrow_x
                self.rightarrow.position.y=arrow_y
                self.slide.position.x=slide_x
                self.slide.position.y=slide_y
                self.screen.fill((0,0,0))
                self.board.display(self.screen)
                self.leftarrow.display(self.screen)
                self.rightarrow.display(self.screen)
                self.slide.display(self.screen)
               
            self.leftarrow.process()
            self.rightarrow.process()
            self.slide.process()
            pygame.display.update()
            self.clock.tick(60)


Game().run()