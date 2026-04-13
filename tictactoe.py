"""
tictactoe.py — Entry point
===========================
Run the game:
    python tictactoe.py

Architecture:
    tictactoe.py  ← entry point (you are here)
    game.py       ← game session, mode selection, round loop
    board.py      ← board state, rendering, win/draw logic
    user_input.py ← user keyboard input & validation
    ai.py         ← Minimax AI engine
    style.py      ← ANSI colors, banner, terminal utilities
"""

import io
import sys

# Force UTF-8 stdout so Unicode box-drawing characters work on Windows
if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

from style import enable_windows_ansi, clear, print_banner
from game  import run


def main():
    enable_windows_ansi()  # Windows < 10 fix — no-op on Linux / macOS
    clear()
    print_banner()
    run()


if __name__ == "__main__":
    main()
