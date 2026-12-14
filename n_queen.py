"""
N-Queen Problem using Backtracking (Constraint Satisfaction Problem)
--------------------------------------------------------------------
Subject : Artificial Intelligence (Lab Assignment)

Problem:
    Place N queens on an N x N chessboard so that no two queens attack
    each other, i.e. no two queens share the same row, column or diagonal.

AI Formulation (CSP):
    Variables   : Q0, Q1, ..., Q(N-1)   -> one queen per row
    Domain      : {0, 1, ..., N-1}      -> column where that queen is placed
    Constraints : for any two queens i and j
                    1. col[i] != col[j]                      (same column)
                    2. |row[i] - row[j]| != |col[i] - col[j]| (same diagonal)
    (Rows never clash because each variable is a different row.)

Search Strategy:
    Depth-First Search with Backtracking.
    - Start with an empty board (initial state).
    - Place a queen in the current row in the first safe column.
    - Move to the next row (go deeper in the search tree).
    - If no column is safe, remove the last queen and try the
      next column in the previous row (BACKTRACK).
    - Goal state: all N queens placed safely.

Time Complexity  : O(N!) in the worst case
Space Complexity : O(N)  for the board + recursion stack
"""

import time


class NQueen:
    def __init__(self, n):
        self.n = n
        self.board = [-1] * n      # board[row] = column of the queen in that row
        self.solutions = []
        self.nodes_explored = 0    # number of states (queen placements) tried
        self.backtracks = 0        # number of times a queen was removed

    def is_safe(self, row, col):
        """Check the CSP constraints for placing a queen at (row, col)."""
        for prev_row in range(row):
            prev_col = self.board[prev_row]

            # Constraint 1: same column
            if prev_col == col:
                return False

            # Constraint 2: same diagonal
            if abs(prev_row - row) == abs(prev_col - col):
                return False

        return True

    def solve(self, row=0, find_all=True, trace=False):
        """
        Recursive backtracking search.
        Returns True when a solution is found and find_all is False
        (so the search can stop early).
        """
        # Goal test: all queens placed
        if row == self.n:
            self.solutions.append(self.board[:])
            if trace:
                print("  >> Goal state reached! Solution found:", self.board)
            return not find_all

        for col in range(self.n):
            self.nodes_explored += 1

            if self.is_safe(row, col):
                self.board[row] = col
                if trace:
                    print(f"  Place queen at row {row}, col {col}  -> {self.board[:row + 1]}")

                if self.solve(row + 1, find_all, trace):
                    return True

                # Backtrack: remove the queen and try the next column
                self.board[row] = -1
                self.backtracks += 1
                if trace:
                    print(f"  Backtrack from row {row}, col {col}")
            elif trace:
                print(f"  Row {row}, col {col} is attacked -> skip")

        return False


def print_board(solution):
    """Print the chessboard with Q for queens and . for empty cells."""
    n = len(solution)
    print("    " + " ".join(str(c) for c in range(n)))
    print("   " + "--" * n)
    for row in range(n):
        line = ""
        for col in range(n):
            line += "Q " if solution[row] == col else ". "
        print(f"{row:2} |" + line)
    print()


def main():
    print("=" * 50)
    print("        N-QUEEN PROBLEM  (Backtracking / CSP)")
    print("=" * 50)

    # ---- Input ----
    while True:
        try:
            n = int(input("Enter the value of N (number of queens): "))
            if n < 1:
                print("N must be at least 1.\n")
                continue
            break
        except ValueError:
            print("Please enter a valid integer.\n")

    print("\nChoose an option:")
    print("  1. Find the first solution")
    print("  2. Find all solutions")
    print("  3. Show step-by-step search (first solution, best for N <= 6)")
    choice = input("Enter choice (1/2/3): ").strip()

    find_all = choice == "2"
    trace = choice == "3"

    # ---- Solve ----
    solver = NQueen(n)
    print()
    if trace:
        print("Search trace:")

    start = time.perf_counter()
    solver.solve(find_all=find_all, trace=trace)
    elapsed = (time.perf_counter() - start) * 1000

    # ---- Output ----
    print()
    if not solver.solutions:
        print(f"No solution exists for N = {n}.")
    elif find_all:
        print(f"Total solutions for N = {n}: {len(solver.solutions)}\n")
        if len(solver.solutions) > 10:
            show = input("Print all boards? (y/n): ").strip().lower() == "y"
        else:
            show = True
        if show:
            for i, sol in enumerate(solver.solutions, 1):
                print(f"Solution {i}: {sol}")
                print_board(sol)
        else:
            print("Solution 1:", solver.solutions[0])
            print_board(solver.solutions[0])
    else:
        print(f"Solution for N = {n}:")
        print("Queen positions (row -> column):", solver.solutions[0])
        print()
        print_board(solver.solutions[0])

    print("-" * 50)
    print(f"Nodes explored : {solver.nodes_explored}")
    print(f"Backtracks     : {solver.backtracks}")
    print(f"Time taken     : {elapsed:.3f} ms")
    print("-" * 50)


if __name__ == "__main__":
    main()
