from Controller.Boardstate import BoardState
import random


def apply_left_move(state: BoardState):
    tiles: list[str] = state.copy_to_list()
    tiles[:] = tiles[1:] + tiles[:1]
    return BoardState.from_list(tiles)


def apply_right_move(state: BoardState):
    tiles: list[str] = state.copy_to_list()
    tiles[:] = tiles[-1:] + tiles[:-1]
    return BoardState.from_list(tiles)


def apply_slide_move(state: BoardState, k: int):
    tiles: list[str] = state.copy_to_list()
    # The slide always affects pieces at index 2 to 2+k 
    # as these tiles are visually positioned inside the "flip" zone
    if k >= 2 and k <= len(tiles):
        tiles[2 : 2 + k] = reversed(tiles[2 : 2 + k])
        return BoardState.from_list(tiles)
    return state


def apply_mix_move(state: BoardState):
    tiles: list[str] = state.copy_to_list()
    random.shuffle(tiles)
    return BoardState.from_list(tiles)


def setDifficulty(state, dif):
    tiles = state.copy_to_list()
    match dif:
        case 1:
            data = tiles[:4]
            random.shuffle(data)
            tiles[:4] = data
        case 2:
            data = tiles[:10]
            random.shuffle(data)
            tiles[:10] = data
        case 3:
            state = apply_mix_move(state)
            tiles = state.copy_to_list()

    return BoardState.from_list(tiles)
