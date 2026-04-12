import time
import pygame
from Controller.Algorithms import AStar
from Controller.Heuristics import manhattan_distance
from Model.TextButton import TextButton
from GameLogic.Operators import BoardState, apply_left_move, apply_right_move, apply_slide_move
from GameLogic.Tree import Node


class HintButton(TextButton):

    def __init__(self, width, height):
        super().__init__("Hint", width, height)
        self.onclickFunction = self.onclick

    def onclick(self, board):
        current_state = board.get_state()
        goal = BoardState.goal_state(board.n_pieces)
        
        if current_state == goal:
            board.hint_move = None
            board.hint_path = []
            return

        # check if we have a cached path and if the current state is on it
        use_cache = False
        if board.hint_path:
            try:
                # Find index of the current state in the cached path
                idx = board.hint_path.index(current_state)
                if idx < len(board.hint_path) - 1:
                    board.hint_path = board.hint_path[idx:]
                    use_cache = True
            except ValueError:
                # Current state is not in the cached path,user deviated
                pass

        if use_cache:
            next_state = board.hint_path[1] 
        else:
            print(f"Searching for new optimal path for hint...")
            
            # Update board state to show calculating label
            board.is_calculating_hint = True
            screen = pygame.display.get_surface()
            if screen:
                board.display(screen)
                pygame.display.flip()
            
            start_time = time.time()
            
            # Use A* with Manhattan distance to find the shortest path
            search_alg = AStar(Node(current_state), goal, manhattan_distance, board=None)
            search_alg.k = board.slide.k
            success, explored_count = search_alg.search()
            
            duration = time.time() - start_time
            board.is_calculating_hint = False # done calculating
            
            if success and len(search_alg.path) > 1:
                board.hint_path = search_alg.path
                next_state = board.hint_path[1]
                print(f"Hint found in {duration:.4f}s: (Explored {explored_count} states)")
            else:
                board.hint_path = []
                board.hint_move = None
                if not success:
                    print(f"Hint: No path found in {duration:.4f}s. Explored {explored_count} states.")
                return

        # Determine which move leads to next state
        k = board.slide.k
        if next_state == apply_slide_move(current_state, k):
            board.hint_move = "slide"
        elif next_state == apply_right_move(current_state):
            board.hint_move = "right"
        elif next_state == apply_left_move(current_state):
            board.hint_move = "left"
        else:
            board.hint_move = None
            board.hint_path = []
            print("Hint: Unexpected error matching next state to move.")
