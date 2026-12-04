"""
game.py
-------
The Tic-Tac-Toe board and its rules.

The board is a list of 9 cells, numbered like a phone keypad minus one:

     0 | 1 | 2
    ---+---+---
     3 | 4 | 5
    ---+---+---
     6 | 7 | 8

Each cell holds "X", "O" or " " (empty). X always moves first.
"""

EMPTY = " "

# The 8 ways to win: 3 rows, 3 columns, 2 diagonals.
LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),   # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),   # columns
    (0, 4, 8), (2, 4, 6),              # diagonals
]


def new_board():
    """An empty board."""
    return [EMPTY] * 9


def legal_moves(board):
    """Indices of the empty cells."""
    return [i for i, c in enumerate(board) if c == EMPTY]


def winner(board):
    """Return "X" or "O" if someone has three in a row, "draw" if the board is full, else None."""
    for a, b, c in LINES:
        if board[a] != EMPTY and board[a] == board[b] == board[c]:
            return board[a]
    return "draw" if EMPTY not in board else None


def other(player):
    """The opponent of a player."""
    return "O" if player == "X" else "X"


def play(board, move, player):
    """Return a NEW board with the move made (the original is not changed)."""
    new = board.copy()
    new[move] = player
    return new


def to_move(board):
    """Whose turn it is: X if both have played the same number of times."""
    return "X" if board.count("X") == board.count("O") else "O"


def show(board):
    """Text picture of the board; empty cells show their number."""
    cells = [c if c != EMPTY else str(i) for i, c in enumerate(board)]
    rows = [" " + " | ".join(cells[r * 3:r * 3 + 3]) for r in range(3)]
    return "\n---+---+---\n".join(rows)
