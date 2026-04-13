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


def choose_mark():
    """Ask the human user to choose X or O. Returns ('X', 'O') or ('O', 'X')."""
    print(f"  {Color.BOLD}Choose your mark:{Color.RESET}")
    print(f"  {Color.RED}X{Color.RESET} → Goes first")
    print(f"  {Color.BLUE}O{Color.RESET} → Goes second")
    print()
    while True:
        choice = prompt("  Your choice [X/O]: ").upper()
        if choice == "X":
            return "X", "O"
        if choice == "O":
            return "O", "X"
        print(f"  {Color.RED}Please enter X or O.{Color.RESET}")


def choose_difficulty():
    """Ask the user to select AI difficulty. Returns 'easy' or 'hard'."""
    print(f"  {Color.BOLD}Select Difficulty:{Color.RESET}")
    print(f"  {Color.GREEN}1{Color.RESET} → Easy (Random moves)")
    print(f"  {Color.RED}2{Color.RESET} → Hard (Unbeatable AI)")
    print()
    while True:
        choice = prompt("  Your choice [1/2]: ")
        if choice == "1":
            return "easy"
        if choice == "2":
            return "hard"
        print(f"  {Color.RED}Please enter 1 or 2.{Color.RESET}")


def setup_players(mode, difficulty, human_mark, other_mark):
    """
    Collect player names based on mode, difficulty, and chosen marks.
    Prevent user from taking the AI's name to avoid logic loopholes.
    """
    print()
    diff_label = "Easy" if difficulty == "easy" else "Hard"
    ai_name = f"Computer [{diff_label}]"

    if mode == 2:
        # vs AI
        while True:
            name = prompt(f"  Your name [default: Player]: ") or "Player"
            if name == ai_name:
                print(f"  {Color.RED}You cannot use the name '{ai_name}'.{Color.RESET}")
                continue
            p1_name = name
            break
        
        p2_name = ai_name
        marks = {p1_name: human_mark, p2_name: other_mark}
        print(f"  {Color.CYAN}{p1_name}{Color.RESET} is {human_mark}")
        print(f"  {Color.MAGENTA}{p2_name}{Color.RESET} is {other_mark} ({diff_label})")
    else:
        # vs Human
        p1_name = prompt(f"  {Color.RED}Player X{Color.RESET} name [default: Player 1]: ") or "Player 1"
        p2_name = prompt(f"  {Color.BLUE}Player O{Color.RESET} name [default: Player 2]: ") or "Player 2"
        marks = {p1_name: "X", p2_name: "O"}

    return p1_name, p2_name, marks


def play_round(mode, difficulty, p1_name, p2_name, marks, scores):
    """
    Play a single round of Tic-Tac-Toe with Undo support.
    """
    board = make_board()
    history = []  # Stack of (board_state_copy, current_player_name)
    
    # AI name detection (prevents imposter loophole)
    ai_name = p2_name if mode == 2 else None

    if marks[p1_name] == "X":
        current, other = p1_name, p2_name
    else:
        current, other = p2_name, p1_name

    while True:
        clear()
        print_banner()
        print_scores(scores, p1_name, p2_name)
        render_board(board)
        
        if history:
            print(f"  {Color.DIM}(Type 'u' to undo last move){Color.RESET}\n")

        mark = marks[current]

        if current == ai_name:
            print(f"  {Color.MAGENTA}[AI] Thinking...{Color.RESET}")
            idx = ai_move(board, mark, marks[p1_name], difficulty)
        else:
            idx = get_move(board, current, mark)
            
            if idx == "undo":
                if not history:
                    continue  # Nothing to undo
                
                # If vs AI, undo TWO moves (Human + AI)
                # If vs Human, undo ONE move
                undo_count = 2 if mode == 2 else 1
                for _ in range(undo_count):
                    if history:
                        board, current = history.pop()
                other = p2_name if current == p1_name else p1_name
                continue

        # Save state before making the move
        history.append((list(board), current))
        board[idx] = mark

        if check_winner(board, mark):
            clear()
            print_banner()
            scores[current] += 1
            print_scores(scores, p1_name, p2_name)
            render_board(board)
            color = Color.RED if mark == "X" else Color.BLUE
            print(f"  {color}{Color.BOLD}*** {current} wins! ***{Color.RESET}\n")
            return

        if board_full(board):
            clear()
            print_banner()
            scores["Draw"] += 1
            print_scores(scores, p1_name, p2_name)
            render_board(board)
            print(f"  {Color.YELLOW}{Color.BOLD}--- It's a draw! ---{Color.RESET}\n")
            return

        current, other = other, current


def run():
    """
    Main game session.
    """
    mode = choose_mode()
    difficulty = None

    if mode == 2:
        difficulty = choose_difficulty()
        human_mark, ai_mark = choose_mark()
    else:
        human_mark, ai_mark = "X", "O"

    p1_name, p2_name, marks = setup_players(mode, difficulty, human_mark, ai_mark)
    scores = {p1_name: 0, p2_name: 0, "Draw": 0}

    while True:
        play_round(mode, difficulty, p1_name, p2_name, marks, scores)

        again = prompt("  Play again? [y/n]: ").lower()
        if again not in ("y", "yes"):
            clear()
            print_banner()
            print(f"  {Color.GREEN}{Color.BOLD}Final Scores:{Color.RESET}")
            print_scores(scores, p1_name, p2_name)
            print(f"  Thanks for playing! Goodbye!\n")
            break
