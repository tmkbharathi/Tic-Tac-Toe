"""
game.py — Game session management
===================================
Coordinates the full game experience:
  - Mode selection (2-player / vs AI)
  - Player name setup
  - Single round loop (play_round)
  - Multi-round session with score tracking (run)
"""

from board      import make_board, render_board, check_winner, board_full
from ai         import ai_move
from user_input import prompt, get_move
from style      import Color, clear, print_banner, print_scores


def choose_mode():
    """Ask the user to select game mode. Returns 1 (2-player) or 2 (vs AI)."""
    print(f"  {Color.BOLD}Select Mode:{Color.RESET}")
    print(f"  {Color.GREEN}1{Color.RESET} → 2 Players (local)")
    print(f"  {Color.GREEN}2{Color.RESET} → vs Computer (AI)")
    print()
    while True:
        choice = prompt("  Your choice [1/2]: ")
        if choice in ("1", "2"):
            return int(choice)
        print(f"  {Color.RED}Please enter 1 or 2.{Color.RESET}")


def setup_players(mode):
    """
    Collect player names based on mode.
    Returns (p1_name, p2_name).
    """
    print()
    p1_name = prompt(f"  {Color.RED}Player X{Color.RESET} name [default: Player 1]: ") or "Player 1"

    if mode == 2:
        p2_name = "Computer [AI]"
        print(f"  {Color.BLUE}Player O{Color.RESET}: {p2_name}")
    else:
        p2_name = prompt(f"  {Color.BLUE}Player O{Color.RESET} name [default: Player 2]: ") or "Player 2"

    return p1_name, p2_name


def play_round(mode, p1_name, p2_name, scores):
    """
    Play a single round of Tic-Tac-Toe.
    Updates scores dict in-place (win or draw).
    """
    board   = make_board()
    marks   = {p1_name: "X", p2_name: "O"}
    current = p1_name
    other   = p2_name

    while True:
        clear()
        print_banner()
        print_scores(scores, p1_name, p2_name)
        render_board(board)

        mark = marks[current]

        # AI makes its move automatically; human is prompted
        if mode == 2 and current == p2_name:
            print(f"  {Color.MAGENTA}[AI] Thinking...{Color.RESET}")
            idx = ai_move(board, "O", "X")
            board[idx] = mark
        else:
            idx = get_move(board, current, mark)
            board[idx] = mark

        # Check win
        if check_winner(board, mark):
            clear()
            print_banner()
            scores[current] += 1
            print_scores(scores, p1_name, p2_name)
            render_board(board)
            color = Color.RED if mark == "X" else Color.BLUE
            print(f"  {color}{Color.BOLD}*** {current} wins! ***{Color.RESET}\n")
            return

        # Check draw
        if board_full(board):
            clear()
            print_banner()
            scores["Draw"] += 1
            print_scores(scores, p1_name, p2_name)
            render_board(board)
            print(f"  {Color.YELLOW}{Color.BOLD}--- It's a draw! ---{Color.RESET}\n")
            return

        # Switch turns
        current, other = other, current


def run():
    """
    Main game session:
    Select mode → set up players → play rounds → show final scores.
    """
    mode = choose_mode()
    p1_name, p2_name = setup_players(mode)
    scores = {p1_name: 0, p2_name: 0, "Draw": 0}

    while True:
        play_round(mode, p1_name, p2_name, scores)

        again = prompt("  Play again? [y/n]: ").lower()
        if again not in ("y", "yes"):
            clear()
            print_banner()
            print(f"  {Color.GREEN}{Color.BOLD}Final Scores:{Color.RESET}")
            print_scores(scores, p1_name, p2_name)
            print(f"  Thanks for playing! Goodbye!\n")
            break
