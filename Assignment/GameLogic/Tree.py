from Controller.Boardstate import BoardState


class Node:
    def __init__(self, state: BoardState, h_cost: float = 0):
        self.state: BoardState = state
        self.parent: Node | None = None
        self.edges: list[Edge] = []
        
        self.g = float('inf')  # Cost from start to here
        self.h = h_cost        # Heuristic: Estimated cost to goal
        self.f = float('inf')  # Total estimated cost (g + h)

    def add_edge(self, to_node: Node, weight: float):
        edge = Edge(self, to_node, weight)
        self.edges.append(edge)
        return edge

    def __lt__(self, other: 'Node'):
        return self.f < other.f

    def __repr__(self):
        return f"Node({self.state}, g={self.g}, h={self.h}, f={self.f})"


class Edge:
    def __init__(self, from_node: Node, to_node: Node, weight: float):
        self.from_node: Node = from_node
        self.to_node: Node = to_node
        self.weight: float = weight
        