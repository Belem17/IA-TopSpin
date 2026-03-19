from Controller.Boardstate import BoardState
import random


def apply_left_move(state):
    tiles = state.copy_to_list()
    if len(tiles) > 0:
        first_tile = tiles.pop(0)
        tiles.append(first_tile)
    return BoardState.from_list(tiles)


def apply_right_move(state):
    tiles = state.copy_to_list()
    if len(tiles) > 0:
        last_tile = tiles.pop()
        tiles.insert(0, last_tile)
    return BoardState.from_list(tiles)


def apply_slide_move(state):
    tiles = state.copy_to_list()
    tiles[2:6] = reversed(tiles[2:6])
    return BoardState.from_list(tiles)

def apply_mix_move(state):
    tiles = state.copy_to_list()
    random.shuffle(tiles)
    return BoardState.from_list(tiles)