from Controller.Boardstate import BoardState

def hamming_distance(state: BoardState, goal_state: BoardState):
    distance = 0
    for i in range(len(state.tiles)):
        if state.tiles[i] != goal_state.tiles[i]:
            distance += 1
    return distance

def manhattan_distance(state: BoardState, goal_state: BoardState):
    n = len(state.tiles)
    goal_indices = {tile: i for i, tile in enumerate(goal_state.tiles)}
    
    total_distance = 0
    for i, tile in enumerate(state.tiles):
        goal_idx = goal_indices[tile]
        dist = abs(i - goal_idx)
        circular_dist = min(dist, n - dist)
        total_distance += circular_dist
        
    return total_distance
