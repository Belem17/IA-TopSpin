import pygame
from collections import deque
from GameLogic.Tree import Node
from GameLogic.Operators import apply_left_move, apply_right_move, apply_slide_move

class BFS:
    def __init__(self, start_node: Node, goal_state, board=None):
        self.start_node = start_node
        self.goal_state = goal_state
        self.visited = set()
        self.path = []
        self.board = board
        self.k = board.slide.k if board else 4

    def search(self):
        queue = deque([self.start_node])
        print(f"Starting BFS search (k={self.k})...")
        
        while queue:
            current_node = queue.popleft()
            
            if len(self.visited) % 1000 == 0 and len(self.visited) > 0:
                print(f"Visited {len(self.visited)} states...")
                if self.board is not None:
                    self.board.set_state(current_node.state)
                    screen = pygame.display.get_surface()
                    if screen:
                        self.board.display(screen)
                        pygame.display.flip()
                    pygame.event.pump()
            
            if current_node.state == self.goal_state:
                print("Goal state found!")
                path = []
                temp_node = current_node
                while temp_node is not None:
                    path.append(temp_node.state)
                    temp_node = temp_node.parent
                self.path = path[::-1]
                return True

            if current_node.state in self.visited:
                continue
                
            self.visited.add(current_node.state)

            children = [
                Node(apply_slide_move(current_node.state, self.k)),
                Node(apply_right_move(current_node.state)),
                Node(apply_left_move(current_node.state))
            ]

            for child_node in children:
                if child_node.state not in self.visited:
                    child_node.parent = current_node
                    queue.append(child_node)

        print("BFS search finished without finding a solution.")
        return False

class DFS:
    def __init__(self, start_node: Node, goal_state, board=None):
        self.start_node = start_node
        self.goal_state = goal_state
        self.visited = set()
        self.path = []
        self.board = board
        self.k = board.slide.k if board else 4

    def search(self):
        stack = [self.start_node]
        print(f"Starting DFS search (k={self.k})...")
        
        while stack:
            current_node = stack.pop()
            
            if len(self.visited) % 1000 == 0 and len(self.visited) > 0:
                print(f"Visited {len(self.visited)} states...")
                if self.board is not None:
                    self.board.set_state(current_node.state)
                    screen = pygame.display.get_surface()
                    if screen:
                        self.board.display(screen)
                        pygame.display.flip()
                    pygame.event.pump()
            
            if current_node.state == self.goal_state:
                print("Goal state found!")
                path = []
                temp_node = current_node
                while temp_node is not None:
                    path.append(temp_node.state)
                    temp_node = temp_node.parent
                self.path = path[::-1]
                return True

            if current_node.state in self.visited:
                continue
                
            self.visited.add(current_node.state)

            children = [
                Node(apply_slide_move(current_node.state, self.k)),
                Node(apply_right_move(current_node.state)),
                Node(apply_left_move(current_node.state))
            ]

            for child_node in children:
                if child_node.state not in self.visited:
                    child_node.parent = current_node
                    stack.append(child_node)

        print("DFS search finished without finding a solution.")
        return False
