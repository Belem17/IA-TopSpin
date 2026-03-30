from Controller.Boardstate import BoardState
import random


def apply_left_move(state):
    tiles = state.copy_to_list()
    tiles[:] = tiles[1:] + tiles[:1]
    return BoardState.from_list(tiles)


def apply_right_move(state):
    tiles = state.copy_to_list()
    tiles[:] = tiles[-1:] + tiles[:-1]
    return BoardState.from_list(tiles)


def apply_slide_move(state,k):
    tiles = state.copy_to_list()
    if(k>=2 & k<=len(tiles)):
        tiles[2:2+k] = reversed(tiles[2:2+k])
        return BoardState.from_list(tiles)
    return state


def apply_mix_move(state):
    tiles = state.copy_to_list()
    random.shuffle(tiles)
    return BoardState.from_list(tiles)
