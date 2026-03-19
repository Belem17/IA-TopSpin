from Model.TextButton import TextButton
import random
import pygame
class Mix(TextButton):
    
    def __init__(self, width, height):
        self.onclickFunction = self.onclick
        super().__init__('Mix me', width, height)

    def onclick(self,board):
        random.shuffle(board.tiles)