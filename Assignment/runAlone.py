import csv
import time
import tracemalloc
from typing import List, Tuple
from Controller.Algorithms import (
    BFS,
    DFS,
    AStar,
    WeightedAStar,
    UniformCostSearch,
    GreedySearch,
    iterativeDeepening,
)
from Controller.Heuristics import hamming_distance, manhattan_distance
from Controller.Boardstate import BoardState
from GameLogic.Tree import Node


class MockBoard:
    def __init__(self, n_pieces):
        self.n_pieces = n_pieces

        class Slide:
            def __init__(self, n):
                self.k = max(2, int(n / 5))

        self.slide = Slide(n_pieces)


def read_board_states(input_file: str) -> List[str]:
    board_states = []
    try:
        with open(input_file, "r") as f:
            for line in f:
                line = line.strip()
                if line:
                    board_states.append(line)
    except FileNotFoundError:
        print(f"Error: Input file '{input_file}' not found.")
        return []

    return board_states


def solve_board_state(initial_state_str, algorithm_name, heuristic=None):
    try:
        tiles = initial_state_str.split()
        board_size = len(tiles)
        initial_state = BoardState.from_list(tiles)
        goal_state = BoardState.goal_state(board_size)
        if sorted(tiles) != sorted(goal_state.copy_to_list()):
            raise ValueError(
                f"Invalid board state. Tiles must be numbers 1 through {board_size} without duplicates."
            )
        start_node = Node(initial_state)
        mock_board = MockBoard(board_size)

        if algorithm_name == "BFS":
            search_alg = BFS(start_node, goal_state, board=mock_board)
        elif algorithm_name == "DFS":
            search_alg = DFS(start_node, goal_state, board=mock_board)
        elif algorithm_name == "UCS":
            search_alg = UniformCostSearch(start_node, goal_state, board=mock_board)
        elif algorithm_name == "A* (Hamming)":
            search_alg = AStar(
                start_node, goal_state, hamming_distance, board=mock_board
            )
        elif algorithm_name == "A* (Manhattan)":
            search_alg = AStar(
                start_node, goal_state, manhattan_distance, board=mock_board
            )
        elif algorithm_name == "WA* (Hamming)":
            search_alg = WeightedAStar(
                start_node, goal_state, hamming_distance, weight=1.5, board=mock_board
            )
        elif algorithm_name == "WA* (Manhattan)":
            search_alg = WeightedAStar(
                start_node, goal_state, manhattan_distance, weight=1.5, board=mock_board
            )
        elif algorithm_name == "Greedy (Hamming)":
            search_alg = GreedySearch(
                start_node, goal_state, mock_board, hamming_distance
            )
        elif algorithm_name == "Greedy (Manhattan)":
            search_alg = GreedySearch(
                start_node, goal_state, mock_board, manhattan_distance
            )
        elif algorithm_name in [
            "Iterative Deepening(5)",
            "Iterative Deepening(10)",
            "Iterative Deepening(15)",
        ]:
            search_alg = iterativeDeepening(start_node, goal_state, mock_board)

        else:
            print(f"Unknown algorithm: {algorithm_name}")
            return False, 0, 0, 0, 0

        tracemalloc.start()

        start_time = time.time()
        if algorithm_name in [
            "Iterative Deepening(5)",
            "Iterative Deepening(10)",
            "Iterative Deepening(15)",
        ]:
            success, explored_count = search_alg.search(heuristic)
        else:
            success, explored_count = search_alg.search()
        end_time = time.time()

        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        memory_used_mb = peak / 1024 / 1024

        duration = end_time - start_time

        path_length = len(search_alg.path) if success else 0

        return success, explored_count, duration, path_length, memory_used_mb

    except Exception as e:
        print(f"Error solving board state '{initial_state_str}': {e}")
        return False, 0, 0, 0, 0


def benchmark_from_input(
    input_file: str = "input.txt",
    output_file: str = "benchmark_results.csv",
    algorithms: List[Tuple[str, object]] = None,
) -> None:
    if algorithms is None:
        algorithms = [
            ("BFS", None),
            ("DFS", None),
            ("UCS", None),
            ("A* (Hamming)", hamming_distance),
            ("A* (Manhattan)", manhattan_distance),
            ("WA* (Hamming)", hamming_distance),
            ("WA* (Manhattan)", manhattan_distance),
            ("Greedy (Hamming)", hamming_distance),
            ("Greedy (Manhattan)", manhattan_distance),
            ("Iterative Deepening(5)", 5),
            ("Iterative Deepening(10)", 10),
            ("Iterative Deepening(15)", 15),
        ]

    board_states = read_board_states(input_file)

    if not board_states:
        print("No board states to process.")
        return

    print(f"Found {len(board_states)} board state(s) in '{input_file}'")

    results = []

    for idx, board_state in enumerate(board_states, 1):
        board_size = len(board_state.split())
        print(
            f"\n[{idx}/{len(board_states)}] Processing board: '{board_state}' (Size: {board_size})"
        )

        for algo_name, extra in algorithms:
            print(f"  Testing {algo_name}...", end=" ", flush=True)

            success, nodes_visited, time_taken, path_length, memory_used = (
                solve_board_state(board_state, algo_name, extra)
            )

            status = "Success" if success else "Failed"
            print(f"{status} ({time_taken:.4f}s, {nodes_visited} nodes)")

            results.append(
                {
                    "Board State": board_state,
                    "Board Size": board_size,
                    "Algorithm": algo_name,
                    "Success": success,
                    "Time (s)": round(time_taken, 5),
                    "Nodes Visited": nodes_visited,
                    "Path Length": path_length,
                    "Memory (MB)": round(memory_used, 3),
                }
            )

    if results:
        try:
            with open(output_file, "w", newline="") as csvfile:
                fieldnames = [
                    "Board State",
                    "Board Size",
                    "Algorithm",
                    "Success",
                    "Time (s)",
                    "Nodes Visited",
                    "Path Length",
                    "Memory (MB)",
                ]
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(results)

            print(f"\n✓ Results saved to '{output_file}'")
        except Exception as e:
            print(f"Error writing to CSV file: {e}")
    else:
        print("No results to save.")


if __name__ == "__main__":
    benchmark_from_input(input_file="input.txt", output_file="benchmark_results.csv")
