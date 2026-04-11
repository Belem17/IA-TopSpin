import csv
import time
from Controller.Algorithms import (
    BFS, DFS, AStar, WeightedAStar, UniformCostSearch, GreedySearch
)
from Controller.Heuristics import hamming_distance, manhattan_distance
from Controller.Boardstate import BoardState
from GameLogic.Tree import Node

# Mock board class to provide 'k' to algorithms without needing Pygame
class MockBoard:
    def __init__(self, n_pieces):
        self.n_pieces = n_pieces
        class Slide:
            def __init__(self, n):
                self.k = max(2, int(n / 5))
        self.slide = Slide(n_pieces)
    
    def set_state(self, state):
        pass # No-op for headless benchmarking

def run_benchmarks():
    # Predefined boards to remove "luck" and ensure consistency across all runs
    scenarios = [
        {
            "label": "Easy", 
            "size": 10, 
            "state": "3 1 4 2 5 6 7 8 9 10"
        },
        {
            "label": "Medium", 
            "size": 10, 
            "state": "3 1 7 5 9 10 2 8 4 6"
        },
        {
            "label": "Hard", 
            "size": 5, 
            "state": "4 2 5 1 3"
        }
    ]

    algorithms = [
        ("BFS", BFS, None),
        ("DFS", DFS, None),
        ("UCS", UniformCostSearch, None),
        ("A* (Hamming)", AStar, hamming_distance),
        ("A* (Manhattan)", AStar, manhattan_distance),
        ("WA* (Hamming)", WeightedAStar, hamming_distance),
        ("WA* (Manhattan)", WeightedAStar, manhattan_distance),
        ("Greedy (Hamming)", GreedySearch, hamming_distance),
        ("Greedy (Manhattan)", GreedySearch, manhattan_distance)
    ]

    results = []
    
    print("Starting benchmarks with predefined boards...")

    for sc in scenarios:
        label = sc["label"]
        size = sc["size"]
        initial_state_str = sc["state"]
        
        goal_state = BoardState.goal_state(size)
        initial_state = BoardState.from_list(initial_state_str.split())
        
        print(f"\nScenario: {label} (Size {size})")
        print(f"Board State: '{initial_state_str}'")

        for algo_name, algo_class, heuristic in algorithms:
            print(f"  Testing {algo_name}:")
            
            for run in range(1, 4):
                mock_board = MockBoard(size)
                start_node = Node(initial_state)
                
                # Instantiate based on algorithm constructor signature
                if algo_class == GreedySearch:
                    search_alg = algo_class(start_node, goal_state, mock_board, heuristic)
                elif heuristic:
                    search_alg = algo_class(start_node, goal_state, heuristic, board=mock_board)
                else:
                    search_alg = algo_class(start_node, goal_state, board=mock_board)

                start_time = time.time()
                success, explored_count = search_alg.search()
                end_time = time.time()
                duration = end_time - start_time
                
                status = "Solved" if success else "Failed"
                print(f"    - Run {run}: {status} in {duration:.4f}s ({explored_count} nodes)")
                
                results.append({
                    "Algorithm": algo_name,
                    "Board Size": size,
                    "Difficulty": label,
                    "Run": run,
                    "Success": success,
                    "Time (s)": round(duration, 5),
                    "Nodes Visited": explored_count
                })

    # Save to CSV
    if results:
        keys = results[0].keys()
        with open('benchmark_results.csv', 'w', newline='') as f:
            dict_writer = csv.DictWriter(f, fieldnames=keys)
            dict_writer.writeheader()
            dict_writer.writerows(results)
        print("\nBenchmarks complete! Results saved to 'benchmark_results.csv'.")
    else:
        print("\nNo benchmarks were completed.")

if __name__ == "__main__":
    run_benchmarks()
