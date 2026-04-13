"""
user_input.py — User input and move prompts
============================================
Handles all keyboard input from players:
  - Generic safe prompt (handles Ctrl+C / EOF gracefully)
  - Move prompt with validation (range check + cell-taken check)

Note: Named 'user_input.py' (not 'input.py') to avoid
      shadowing Python's built-in input() function.
"""

import sys
from style import Color


def prompt(msg):
    """
    Display msg and return stripped user input.
    Exits gracefully on Ctrl+C or EOF.
    """
    try:
        return input(msg).strip()
    except (EOFError, KeyboardInterrupt):
        print("\n\nThanks for playing! Goodbye!")
        sys.exit(0)


def get_move(board, player_name, mark):
    """
    Ask the player to pick a cell (1-9) and return its board index (0-8).
    Keeps prompting until a valid, unoccupied cell is chosen.
    Typing q / quit / exit exits the game immediately.
    """
    mark_color = Color.RED if mark == "X" else Color.BLUE

    while True:
        raw = prompt(
            f"  {Color.BOLD}{player_name}{Color.RESET} "
            f"({mark_color}{mark}{Color.RESET}) "
            f"→ Enter cell [1-9]: "
        )

        # Allow quitting or undoing
        choice = raw.lower()
        if choice in ("q", "quit", "exit"):
            print(f"\n  {Color.YELLOW}Game abandoned. Goodbye!{Color.RESET}\n")
            sys.exit(0)
        
        if choice in ("u", "undo"):
            return "undo"

        # Validate range
        if raw.isdigit() and 1 <= int(raw) <= 9:
            idx = int(raw) - 1
            if board[idx] not in ("X", "O"):
                return idx                                       # valid move
            print(f"  {Color.RED}Cell already taken. Choose another.{Color.RESET}")
        else:
            print(f"  {Color.RED}Invalid input. Enter a number 1-9 (or 'q' to quit).{Color.RESET}")
