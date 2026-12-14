

from heapq import heappop, heappush
from itertools import count
from time import perf_counter

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
SAMPLE = (1, 3, 6, 5, 0, 2, 4, 7, 8)
MOVES = ((-1, 0, "Up"), (0, 1, "Right"), (1, 0, "Down"), (0, -1, "Left"))


def solvable(board):
    tiles = [tile for tile in board if tile]
    return sum(a > b for i, a in enumerate(tiles) for b in tiles[i + 1:]) % 2 == 0


def manhattan(board):
    return sum(
        abs(i // 3 - (tile - 1) // 3) + abs(i % 3 - (tile - 1) % 3)
        for i, tile in enumerate(board) if tile
    )


def search(start):
    
    if not solvable(start):
        return None

    order = count()
    h = manhattan(start)
    queue = [(h, h, next(order), 0, start)]
    costs = {start: 0}
    parents = {start: (None, "Start")}

    while queue:
        _, h, _, g, board = heappop(queue)
        if g != costs[board]:
            continue
        yield board, g, h
        if board == GOAL:
            path = []
            while board is not None:
                previous, move = parents[board]
                path.append((move, board))
                board = previous
            return path[::-1]

        blank = board.index(0)
        row, col = divmod(blank, 3)
        for dr, dc, move in MOVES:
            r, c = row + dr, col + dc
            if not (0 <= r < 3 and 0 <= c < 3):
                continue
            target = r * 3 + c
            candidate = list(board)
            candidate[blank], candidate[target] = candidate[target], 0
            candidate = tuple(candidate)
            if candidate in costs and costs[candidate] <= g + 1:
                continue
            costs[candidate] = g + 1
            parents[candidate] = board, move
            h = manhattan(candidate)
            heappush(queue, (g + 1 + h, h, next(order), g + 1, candidate))


def print_board(board):
    border = "+---+---+---+"
    print(border)
    for row in range(0, 9, 3):
        print("| " + " | ".join(str(tile) if tile else " " for tile in board[row:row + 3]) + " |")
        print(border)


def main():
    print("=" * 44)
    print("          8-PUZZLE SOLVER  (A*)")
    print("=" * 44)
    print("Goal board")
    print_board(GOAL)
    while True:
        raw = input("Enter 9 tiles (0 = blank), or Press Enter for the sample puzzle: ").strip()
        try:
            board = tuple(map(int, raw.replace(",", " ").split())) if raw else SAMPLE
            if sorted(board) == list(range(9)):
                break
        except ValueError:
            pass
        print("Use each number from 0 to 8 exactly once.")

    print("\nStarting board")
    print_board(board)
    if not solvable(board):
        print("No solution exists. This board has an odd inversion count.")
        return

    print("\n1. Show the solution boards")
    print("2. Trace the search, then show the solution boards")
    print("3. View the solution one move at a time")
    while True:
        mode = input("Enter choice (1/2/3) [1]: ").strip() or "1"
        if mode in ("1", "2", "3"):
            break
        print("Choose 1, 2, or 3.")

    steps = search(board)
    examined = 0
    started = perf_counter()
    trace_time = 0
    while True:
        try:
            state, g, h = next(steps)
        except StopIteration as end:
            solution = end.value
            break
        examined += 1
        if mode == "2":
            trace_started = perf_counter()
            print(f"\nExamined #{examined}  |  g={g}  h={h}  f={g + h}")
            print_board(state)
            trace_time += perf_counter() - trace_started
    elapsed = (perf_counter() - started - trace_time) * 1000

    print("\nShortest solution (directions describe the blank)")
    for number, (move, state) in enumerate(solution):
        if number and mode == "3":
            input("Press Enter for the next move…")
        print(f"\nMove {number} — {move}")
        print_board(state)

    print("-" * 44)
    print(f"Moves             : {len(solution) - 1}")
    print(f"Boards examined   : {examined}")
    print(f"Search time       : {elapsed:.3f} ms")
    print("-" * 44)


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nSession ended.")
