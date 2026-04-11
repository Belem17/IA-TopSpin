import pygame
import heapq
from collections import deque
from GameLogic.Tree import Node
from GameLogic.Operators import apply_left_move, apply_right_move, apply_slide_move
from Controller.Heuristics import hamming_distance, manhattan_distance
import heapq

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

class AStar:
    def __init__(self, start_node: Node, goal_state, heuristic_func, board=None):
        self.start_node = start_node
        self.goal_state = goal_state
        self.heuristic_func = heuristic_func
        self.visited = {}
        self.path = []
        self.board = board
        self.k = board.slide.k if board else 4

    def search(self):
        self.start_node.g = 0
        self.start_node.h = self.heuristic_func(self.start_node.state, self.goal_state)
        self.start_node.f = self.start_node.g + self.start_node.h
        
        pq = [(self.start_node.f, 0, self.start_node)]
        self.visited[self.start_node.state] = 0
        
        counter = 1
        expanded_nodes = 0
        print(f"Starting A* search (k={self.k})...")
        
        while pq:
            _, _, current_node = heapq.heappop(pq)
            expanded_nodes += 1
            
            if expanded_nodes % 1000 == 0:
                print(f"Explored {expanded_nodes} states...")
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

            children_states = [
                apply_slide_move(current_node.state, self.k),
                apply_right_move(current_node.state),
                apply_left_move(current_node.state)
            ]

            for next_state in children_states:
                new_g = current_node.g + 1
                
                if next_state not in self.visited or new_g < self.visited[next_state]:
                    self.visited[next_state] = new_g
                    h = self.heuristic_func(next_state, self.goal_state)
                    f = new_g + h
                    child_node = Node(next_state)
                    child_node.g = new_g
                    child_node.h = h
                    child_node.f = f
                    child_node.parent = current_node
                    heapq.heappush(pq, (f, counter, child_node))
                    counter += 1

        print("A* search finished without finding a solution.")
        return False

class WeightedAStar:
    def __init__(self, start_node: Node, goal_state, heuristic_func, weight=1.5, board=None):
        self.start_node = start_node
        self.goal_state = goal_state
        self.heuristic_func = heuristic_func
        self.weight = weight
        self.visited = {}
        self.path = []
        self.board = board
        self.k = board.slide.k if board else 4

    def search(self):
        self.start_node.g = 0
        self.start_node.h = self.heuristic_func(self.start_node.state, self.goal_state)
        self.start_node.f = self.start_node.g + self.weight * self.start_node.h
        
        pq = [(self.start_node.f, 0, self.start_node)]
        self.visited[self.start_node.state] = 0
        
        counter = 1
        print(f"Starting Weighted A* search (weight={self.weight}, k={self.k})...")
        
        while pq:
            _, _, current_node = heapq.heappop(pq)
            
            if len(self.visited) % 1000 == 0:
                print(f"Explored {len(self.visited)} states...")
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

            children_states = [
                apply_slide_move(current_node.state, self.k),
                apply_right_move(current_node.state),
                apply_left_move(current_node.state)
            ]

            for next_state in children_states:
                new_g = current_node.g + 1
                
                if next_state not in self.visited or new_g < self.visited[next_state]:
                    self.visited[next_state] = new_g
                    h = self.heuristic_func(next_state, self.goal_state)
                    f = new_g + self.weight * h
                    child_node = Node(next_state)
                    child_node.g = new_g
                    child_node.h = h
                    child_node.f = f
                    child_node.parent = current_node
                    heapq.heappush(pq, (f, counter, child_node))
                    counter += 1

        print("Weighted A* search finished without finding a solution.")
        return False

class UniformCostSearch:
    def __init__(self, start_node: Node, goal_state, board=None):
        self.start_node = start_node
        self.goal_state = goal_state
        self.visited = {}
        self.path = []
        self.board = board
        self.k = board.slide.k if board else 4

    def search(self):
        self.start_node.g = 0
        
        pq = [(self.start_node.g, 0, self.start_node)]
        self.visited[self.start_node.state] = 0
        
        counter = 1
        expanded_nodes = 0
        print(f"Starting Uniform Cost Search (k={self.k})...")
        
        while pq:
            _, _, current_node = heapq.heappop(pq)
            expanded_nodes += 1
            
            if expanded_nodes % 1000 == 0:
                print(f"Explored {expanded_nodes} states...")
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

            children_states = [
                apply_slide_move(current_node.state, self.k),
                apply_right_move(current_node.state),
                apply_left_move(current_node.state)
            ]

            for next_state in children_states:
                new_g = current_node.g + 1
                
                if next_state not in self.visited or new_g < self.visited[next_state]:
                    self.visited[next_state] = new_g
                    child_node = Node(next_state)
                    child_node.g = new_g
                    child_node.parent = current_node
                    heapq.heappush(pq, (new_g, counter, child_node))
                    counter += 1

        print("Uniform Cost Search finished without finding a solution.")
        return False

class iterativeDeepening:
    def __init__(self,start_node,goal_state,board):
        self.start_node=start_node
        self.goal_state=goal_state
        self.board=board
        self.path = []
        self.k = board.slide.k if board else 4

    def  DLS(self,current_node,target,maxDepth):
        self.board.set_state(current_node.state)
        screen = pygame.display.get_surface()
        if screen:
            self.board.display(screen)
            pygame.display.flip()
        pygame.event.pump()
        if(current_node.state==target):
            print("Goal state found!")
            path = []
            temp_node = current_node
            while temp_node is not None:
                path.append(temp_node.state)
                temp_node = temp_node.parent
            self.path = path[::-1]
            return True
        if(maxDepth<=0):
            return False
        
        children_states = [
                apply_slide_move(current_node.state, self.k),
                apply_right_move(current_node.state),
                apply_left_move(current_node.state)
        ]
        for i in children_states:
            if(self.DLS(Node(i),target,maxDepth-1)):
                return True
            
        return False
    
    def search(self, maxDepth):
        for i in range(maxDepth+1):
            if (self.DLS(self.start_node, self.goal_state, i)):
                return True
        return False
class GreedySearch:
    def __init__(self, start_node, goal_state, board, heuristic_func):
        self.start_node = start_node
        self.goal_state = goal_state
        self.board = board
        self.heuristic = heuristic_func
        self.path = []
        self.k = board.slide.k if board else 4

    def search(self):
        priority_queue = []
        start_h = self.heuristic(self.start_node.state,self.goal_state)
        heapq.heappush(priority_queue, (start_h, self.start_node))

        visited = set()

        while priority_queue:
            current_h, current_node = heapq.heappop(priority_queue)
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
            if current_node.state in visited:
                continue
            
            visited.add(current_node.state)

            moves = [
                apply_slide_move(current_node.state, self.k),
                apply_right_move(current_node.state),
                apply_left_move(current_node.state)
            ]

            for next_state in moves:
                if next_state and next_state not in visited:
                    child_node = Node(next_state)
                    child_node.h = self.heuristic(next_state,self.goal_state)
                    heapq.heappush(priority_queue, (child_node.h, child_node))
        
        return False

        