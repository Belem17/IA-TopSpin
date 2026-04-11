from Controller.Algorithms import DFS, BFS, WeightedAStar, AStar, iterativeDeepening, UniformCostSearch,GreedySearch
from Controller.Heuristics import hamming_distance, manhattan_distance
from Model.TextButton import TextButton
from GameLogic.Operators import BoardState
from GameLogic.Tree import Node


class SolveButton(TextButton):

    def __init__(self, width, height):
        super().__init__("Solve", width, height)
        self.onclickFunction = self.onclick

    def onclick(self, board):
        start_node = Node(board.get_state())
        goal = BoardState.goal_state(board.n_pieces)
        
        algorithm_name = board.algorithm_dropdown.get_selected_option()
        
        if algorithm_name == "BFS":
            search_alg = BFS(start_node, goal, board=board)
        elif algorithm_name == "DFS":
            search_alg = DFS(start_node, goal, board=board)
        elif algorithm_name == "UCS":
            search_alg = UniformCostSearch(start_node, goal, board=board)
        elif algorithm_name == "A* (Hamming)":
            search_alg = AStar(start_node, goal, hamming_distance, board=board)
        elif algorithm_name == "A* (Manhattan)":
            search_alg = AStar(start_node, goal, manhattan_distance, board=board)
        elif algorithm_name == "WA* (Hamming)":
            search_alg = WeightedAStar(start_node, goal, hamming_distance, weight=1.5, board=board)
        elif algorithm_name == "WA* (Manhattan)":
            search_alg = WeightedAStar(start_node, goal, manhattan_distance, weight=1.5, board=board)
        elif algorithm_name=="Iterative Deepening":
            max_depth = int(board.maxDepth_dropdown.get_selected_option())
            search_alg = iterativeDeepening(start_node, goal, board)
        elif algorithm_name=="Best First Choice(Hamming)":
            search_alg=GreedySearch(start_node,goal,board,hamming_distance)
        elif algorithm_name=="Best First Choice(Manhattan)":
            search_alg=GreedySearch(start_node,goal,board,manhattan_distance)
        else:
            print(f"Algorithm {algorithm_name} not implemented.")
            return

        if algorithm_name == "Iterative Deepening":
            if search_alg.search(max_depth):
                board.solution_path = search_alg.path
                board.last_update_time = 0
            else:
                print(f"{algorithm_name}: No path found.")
        else:
            if search_alg.search():
                board.solution_path = search_alg.path
                board.last_update_time = 0
            else:
                print(f"{algorithm_name}: No path found.")
