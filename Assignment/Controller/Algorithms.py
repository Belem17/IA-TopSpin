import pygame
import heapq
import time
from collections import deque
from GameLogic.Tree import Node
from GameLogic.Operators import apply_left_move, apply_right_move, apply_slide_move
from Controller.Heuristics import hamming_distance, manhattan_distance

class BFS:
    def __init__(self, start_node: Node, goal_state, board=None):
        self.start_node = start_node
        self.goal_state = goal_state
        self.visited = set()
        self.path = []
        self.board = board
        self.k = board.slide.k if board else 4

    def search(self):
        # Using a deque for O(1) popleft to ensure we explore levels in order (shortest path first)
        queue = deque([self.start_node])
        
        while queue:
            current_node = queue.popleft()
            
            if current_node.state == self.goal_state:
                self.path = r_path(current_node)
                return True, len(self.visited)

            if current_node.state in self.visited:
                continue
                
            self.visited.add(current_node.state)

            # Visually updating the board every 1000 states so the user can see progress 
            # without significantly slowing down the search
            if len(self.visited) % 1000 == 0:
                if self.board is not None:
                    update_board(self.board,current_node.state)

            children = [
                Node(apply_slide_move(current_node.state, self.k)),
                Node(apply_right_move(current_node.state)),
                Node(apply_left_move(current_node.state))
            ]

            for child_node in children:
                if child_node.state not in self.visited:
                    child_node.parent = current_node
                    queue.append(child_node)

        return False, len(self.visited)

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
        
        while stack:
            current_node = stack.pop()
            
            if current_node.state == self.goal_state:
                self.path = r_path(current_node)
                return True, len(self.visited)

            if current_node.state in self.visited:
                continue
                
            self.visited.add(current_node.state)

            if len(self.visited) % 1000 == 0:
                if self.board is not None:
                    update_board(self.board,current_node.state)

            children = [
                Node(apply_slide_move(current_node.state, self.k)),
                Node(apply_right_move(current_node.state)),
                Node(apply_left_move(current_node.state))
            ]

            for child_node in children:
                if child_node.state not in self.visited:
                    child_node.parent = current_node
                    stack.append(child_node)

        return False, len(self.visited)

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
        
        while pq:
            _, _, current_node = heapq.heappop(pq)
            expanded_nodes += 1
            
            if expanded_nodes % 1000 == 0:
                if self.board is not None:
                    update_board(self.board,current_node.state)

            if current_node.state == self.goal_state:
                self.path = r_path(current_node)
                return True, expanded_nodes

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

        return False, expanded_nodes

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
        expanded_nodes = 0
        
        while pq:
            _, _, current_node = heapq.heappop(pq)
            expanded_nodes += 1
            
            if expanded_nodes % 1000 == 0:
                if self.board is not None:
                    update_board(self.board,current_node.state)

            if current_node.state == self.goal_state:
                self.path = r_path(current_node)
                return True, expanded_nodes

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

        return False, expanded_nodes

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
        
        while pq:
            _, _, current_node = heapq.heappop(pq)
            expanded_nodes += 1
            
            if expanded_nodes % 1000 == 0:
                if self.board is not None:
                    update_board(self.board,current_node.state)

            if current_node.state == self.goal_state:
                self.path = r_path(current_node)
                return True, expanded_nodes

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

        return False, expanded_nodes

class iterativeDeepening:
    def __init__(self,start_node,goal_state,board):
        self.start_node=start_node
        self.goal_state=goal_state
        self.board=board
        self.path = []
        self.k = board.slide.k if board else 4
        self.explored_nodes = 0

    def  DLS(self,current_node,target,maxDepth):
        self.explored_nodes += 1
        if self.explored_nodes % 1000 == 0:
            update_board(self.board,current_node.state)
        
        if(current_node.state==target):
            self.path = r_path(current_node)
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
        self.explored_nodes = 0
        for i in range(maxDepth+1):
            if (self.DLS(self.start_node, self.goal_state, i)):
                return True, self.explored_nodes
        return False, self.explored_nodes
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
            
            if current_node.state == self.goal_state: 
                self.path = r_path(current_node)
                return True, len(visited)
            if current_node.state in visited:
                continue
            
            visited.add(current_node.state)
            
            if len(visited) % 1000 == 0:
                update_board(self.board,current_node.state)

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
        
        return False, len(visited)


def update_board(board,current_node_state):
    board.set_state(current_node_state)
    if pygame.display.get_init():
        screen = pygame.display.get_surface()
        if screen:
            board.display(screen)
            pygame.display.flip()
        pygame.event.pump()

def r_path(current_node):
    path = []
    temp_node = current_node
    while temp_node is not None:
        path.append(temp_node.state)
        temp_node = temp_node.parent
    return path[::-1]