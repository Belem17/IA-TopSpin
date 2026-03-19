from Model.TextButton import TextButton
from GameLogic.mechanics import apply_mix_move
import random
import pygame

class Mix(TextButton):
    
    def __init__(self, width, height):
        self.onclickFunction = self.onclick
        super().__init__('Mix', width, height)

    def onclick(self,board):
        board.tiles = apply_mix_move(board._state).tiles