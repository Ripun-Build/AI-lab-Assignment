"""Play and analyze Tic-Tac-Toe using minimax."""

from functools import lru_cache

EMPTY = "." * 9
LINES = (
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
)
OUTCOMES = {-1: "Loss", 0: "Draw", 1: "Win"}


def winner(board):
    for a, b, c in LINES:
        if board[a] != "." and board[a] == board[b] == board[c]:
            return board[a]
    return None


def play(board, cell, turn):
    return board[:cell] + turn + board[cell + 1:]


def other(turn):
    return "O" if turn == "X" else "X"


@lru_cache(maxsize=None)
def score(board, turn):
    """Best guaranteed outcome from the current player's perspective."""
    won = winner(board)
    if won:
        return 1 if won == turn else -1
    if "." not in board:
        return 0
    return max(value for _, value in options(board, turn))


def options(board, turn):
    if winner(board):
        return []
    return [
        (cell, -score(play(board, cell, turn), other(turn)))
        for cell, mark in enumerate(board) if mark == "."
    ]


def print_board(board):
    border = "+---+---+---+"
    print(border)
    for row in range(0, 9, 3):
        cells = [board[i] if board[i] != "." else str(i + 1) for i in range(row, row + 3)]
        print("| " + " | ".join(cells) + " |")
        print(border)


def main():
    print("=" * 39)
    print("       TIC-TAC-TOE  (MINIMAX)")
    print("=" * 39)
    print("1. Play against the computer as X")
    print("2. Play against the computer as O")
    print("3. Analyze both sides")
    while True:
        mode = input("Choose 1, 2, or 3 [1]: ").strip() or "1"
        if mode in ("1", "2", "3"):
            break
    human = {"1": "X", "2": "O", "3": None}[mode]
    board, turn = EMPTY, "X"
    while True:
        print()
        print_board(board)
        won = winner(board)
        if won:
            print(f"{won} wins.")
            return
        if "." not in board:
            print("Draw.")
            return

        moves = options(board, turn)
        best = max(value for _, value in moves)
        optimal = [cell for cell, value in moves if value == best]
        if human and turn != human:
            cell = optimal[0]
            print(f"Computer ({turn}) chooses square {cell + 1}.")
        else:
            print(f"{turn} to move. Best guaranteed result: {OUTCOMES[best]}.")
            print("Optimal squares: " + ", ".join(str(cell + 1) for cell in optimal))
            print("Enter ? to compare all legal moves or q to quit.")
            while True:
                choice = input(f"{turn}, choose a square (1–9): ").strip().lower()
                if choice == "q":
                    return
                if choice == "?":
                    for cell, value in moves:
                        label = " (optimal)" if value == best else ""
                        print(f"  {cell + 1}: {OUTCOMES[value]}{label}")
                elif choice in "123456789" and len(choice) == 1 and board[int(choice) - 1] == ".":
                    cell = int(choice) - 1
                    break
                else:
                    print("Choose an empty numbered square.")
        board = play(board, cell, turn)
        turn = other(turn)


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nSession ended.")
