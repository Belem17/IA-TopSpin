import pygame
from Model.Board import Board



class Game:
 
    def __init__(self):
        pygame.init()
        pygame.display.set_caption('Top Spin')
        self.width, self.height = 640, 480
        self.screen=pygame.display.set_mode((self.width,self.height),pygame.RESIZABLE)
        self.clock=pygame.time.Clock()
        self.board=Board()

    def run(self):
        while True:
            self.width,self.height=self.screen.get_size()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()

            x = (self.width- self.board.width) // 2
            y = (self.height - self.board.height) // 2
            if(x != self.board.position.x or y != self.board.position.y):
                self.board.position.x = x
                self.board.position.y = y
                self.screen.fill((0,0,0))
                self.board.display(self.screen)
            

            pygame.display.update()
            self.clock.tick(60)


Game().run()