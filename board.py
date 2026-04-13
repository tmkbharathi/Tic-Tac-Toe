"""
board.py — Board state, rendering, and win/draw detection
=========================================================
Handles everything related to the game board:
  - Creating a fresh board
  - Rendering it to the terminal
  - Checking for a winner or a draw
  - Listing available moves
"""

from style import Color


# All 8 winning combinations (by board index 0-8)
WIN_COMBOS = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),   # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),   # columns
    (0, 4, 8), (2, 4, 6),               # diagonals
]


def make_board():
    """Return a fresh board with cells labelled 1-9."""
    return [str(i) for i in range(1, 10)]


def render_board(board):
    """Print the current board state with colored marks."""
    CELL_COLOR = {
        "X": Color.RED  + Color.BOLD,
        "O": Color.BLUE + Color.BOLD,
    }

    def fmt(cell):
        # Played cells get their mark color; empty cells are dimmed numbers
        if cell in ("X", "O"):
            return CELL_COLOR[cell] + cell + Color.RESET
        return Color.DIM + cell + Color.RESET

    r = board
    lines = [
        "",
        f"  {fmt(r[0])} │ {fmt(r[1])} │ {fmt(r[2])}",
        f" ───┼───┼───",
        f"  {fmt(r[3])} │ {fmt(r[4])} │ {fmt(r[5])}",
        f" ───┼───┼───",
        f"  {fmt(r[6])} │ {fmt(r[7])} │ {fmt(r[8])}",
        "",
    ]
    print("\n".join(lines))


def check_winner(board, mark):
    """Return True if the given mark occupies any winning combination."""
    return any(board[a] == board[b] == board[c] == mark for a, b, c in WIN_COMBOS)


def board_full(board):
    """Return True if all 9 cells are occupied (draw condition)."""
    return all(cell in ("X", "O") for cell in board)


def available_moves(board):
    """Return a list of indices for cells that are still empty."""
    return [i for i, cell in enumerate(board) if cell not in ("X", "O")]
