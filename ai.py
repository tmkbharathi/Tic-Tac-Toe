"""
ai.py — Minimax AI Engine for Tic-Tac-Toe
==========================================
Contains the Minimax algorithm and AI move selector.

How it works:
  - minimax() recursively simulates every possible game state.
  - At each AI turn   → it maximizes the score.
  - At each human turn → it minimizes the score.
  - Terminal scores: AI win = +10, Human win = -10, Draw = 0.
  - ai_move() picks the move with the highest minimax score.

Imports available_moves and win/draw checks from board.py
to avoid duplicating game logic.
"""

import random
from board import available_moves, check_winner, board_full


def minimax(board, depth, is_maximizing, ai_mark, human_mark):
    """
    Recursively evaluate all possible game states with depth awareness.

    Args:
        board         : Current board state.
        depth         : Current depth in the search tree.
        is_maximizing : True if it's the AI's turn; False for the human's turn.
        ai_mark       : The mark used by the AI.
        human_mark    : The mark used by the human.

    Returns:
        int: Score where closer wins are valued higher.
    """
    # ── Terminal states ──────────────────────────────────────────────────────────
    # We subtract depth from a win (so faster wins = bigger numbers)
    # and add depth to a loss (so slower losses = bigger numbers)
    if check_winner(board, ai_mark):
        return 10 - depth
    if check_winner(board, human_mark):
        return depth - 10
    if board_full(board):
        return 0

    moves = available_moves(board)

    if is_maximizing:
        best = -999
        for i in moves:
            board[i] = ai_mark
            score = minimax(board, depth + 1, False, ai_mark, human_mark)
            board[i] = str(i + 1)
            best = max(best, score)
        return best
    else:
        best = 999
        for i in moves:
            board[i] = human_mark
            score = minimax(board, depth + 1, True, ai_mark, human_mark)
            board[i] = str(i + 1)
            best = min(best, score)
        return best


def ai_move(board, ai_mark, human_mark, difficulty="hard"):
    """
    Choose a move for the AI.
    - 'hard': uses optimized minimax (unbeatable).
    - 'easy': picks a random available cell.

    Args:
        board      : Current board state.
        ai_mark    : AI's mark (X or O).
        human_mark : Human's mark (X or O).
        difficulty : 'easy' or 'hard'.

    Returns:
        int: Index (0-8) of the chosen move.
    """
    moves = available_moves(board)
    if not moves:
        return None

    if difficulty == "easy":
        # Smart Easy: Take the win if it exists, otherwise pick random
        for i in moves:
            board[i] = ai_mark
            if check_winner(board, ai_mark):
                board[i] = str(i + 1)
                return i
            board[i] = str(i + 1)
        return random.choice(moves)

    # Hard Mode: Minimax with tied score randomization
    best_score = -999
    best_moves = []

    for i in moves:
        board[i] = ai_mark
        score    = minimax(board, 0, False, ai_mark, human_mark)
        board[i] = str(i + 1)

        if score > best_score:
            best_score = score
            best_moves = [i]
        elif score == best_score:
            best_moves.append(i)

    return random.choice(best_moves)
