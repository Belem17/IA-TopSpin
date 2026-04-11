class BoardState:
    def __init__(self, tiles):
        self.tiles = tuple(tiles) if hasattr(tiles, "__iter__") else tiles

    # Essential for set-based visit tracking and hash map lookups in search algorithms
    def __eq__(self, other):
        if isinstance(other, BoardState):
            return self.tiles == other.tiles
        return False

    def __hash__(self):
        return hash(self.tiles)

    def __str__(self):
        return " ".join(self.tiles)

    def copy_to_list(self):
        return list(self.tiles)

    @staticmethod
    def from_list(tiles_list):
        return BoardState(tiles_list)

    @staticmethod
    def goal_state(n):
        if n < 2:
            return None
        return BoardState.from_list([str(i) for i in range(1, n + 1)])
