# Top Spin Puzzle Solver

A graphical implementation and solver for the "Top Spin" puzzle, developed in Python using Pygame. This project explores various search algorithms to solve the puzzle from any given state.

## Overview

Top Spin is a puzzle consisting of a closed track with a set of numbered tiles. The player can perform two main operations:
1.  **Rotate:** Move the tiles clockwise or counter-clockwise along the track.
2.  **Slide (Flip):** Reverse the order of a specific subset of tiles within a special "slide" section.

The goal is to arrange the tiles in sequential order (1 to N).

## Prerequisites

-   Python 3.x
-   Pygame-ce

## Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd Assignment
    ```

2.  **Create and activate a virtual environment (optional but recommended):**
    ```bash
    python -m venv .venv
    # On macOS/Linux:
    source .venv/bin/activate
    # On Windows:
    .venv\Scripts\activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install pygame-ce 
    ```

## Running the Program

### Start the Game

To launch the game with the default menu:
```bash
python game.py
```

### Start with an Initial State

You can provide a text file containing the initial tile configuration as an argument:
```bash
python game.py input.txt
```
The file should contain space-separated numbers (e.g., `1 3 2 4 5 6 7 8 9 10`). Supported board sizes are 5, 10, 15, and 20 tiles.

## How to Use

### Menu

-   **Easy / Medium / Hard:** Select the difficulty level (number of initial shuffles).
-   **+ / - Buttons:** Adjust the number of pieces on the board (5, 10, 15, or 20).
-   **Exit:** Close the application.

### Gameplay

-   **Left/Right Arrows:** Rotate the track.
-   **Slide (Middle Button):** Reverse the tiles currently inside the slide area.
-   **Mix:** Randomly shuffle the board.
-   **Algorithm Dropdown:** Select a search algorithm to solve the puzzle.
-   **Max Depth Dropdown:** Set the maximum depth for depth-limited or iterative deepening searches.
-   **Solve:** Execute the selected algorithm. Once a solution is found, the game will automatically animate the sequence of moves to reach the goal state.
-   **Hint:** Highlights the best next move (Rotate Left, Rotate Right, or Slide) to solve the puzzle in the minimum number of steps. It calculates the full optimal path once and caches it for instant subsequent hints.
-   Press **ESC** to return to the main menu or reset the board.

## Implemented Algorithms

-   **BFS (Breadth-First Search)** Explores all nodes at the current depth before moving deeper, guaranteeing the shortest path.
-   **DFS (Depth-First Search):** Explores as far as possible along each branch before backtracking.
-   **UCS (Uniform Cost Search):** Expands the node with the lowest path cost.
-   **A\* (A-Star):** Uses `f(n) = g(n) + h(n)` to find the optimal path efficiently.
    -   **Hamming Distance:** Number of tiles not in their goal position.
    -   **Manhattan Distance:** Total distance each tile must move to reach its goal position.
-   **WA\* (Weighted A\*):** Biases the search towards the goal using a weight on the heuristic (`f(n) = g(n) + W * h(n)`), often finding solutions faster but not necessarily the shortest.
-   **Iterative Deepening:** Repeatedly applies depth-limited search with increasing limits, combining BFS's optimality with DFS's space efficiency.
-   **Best First Choice (Greedy):** Expands the node that appears closest to the goal based only on the heuristic (`f(n) = h(n)`).

## Game Mechanics

-   **Dynamic Slide Size:** The number of tiles flipped by the slide ($k$) scales with the board size:
    -   5 or 10 pieces: 2-tile flip.
    -   15 pieces: 3-tile flip.
    -   20 pieces: 4-tile flip.
-   **Win Condition:** The puzzle is solved when tiles are in clockwise order starting from 1 (e.g., `1 2 3 ... N`).

## Project Structure

-   `game.py`: Entry point of the application.
-   `Model/`: Contains the logic for board representation, UI components, and game state.
-   `View/`: Handles the rendering of the menu and game interface.
-   `Controller/`: Implements the search algorithms and heuristics.
-   `GameLogic/`: Core operators for puzzle manipulation and tree structure for searches.
-   `Assets/`: Image assets for the UI.
