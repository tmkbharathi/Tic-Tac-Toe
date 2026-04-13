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

from board import available_moves, check_winner, board_full


def minimax(board, is_maximizing, ai_mark, human_mark):
    """
    Recursively evaluate all possible game states.

    Args:
        board         : Current board state (list of 9 strings).
        is_maximizing : True if it's the AI's turn; False for the human's turn.
        ai_mark       : The mark used by the AI   (e.g. "O").
        human_mark    : The mark used by the human (e.g. "X").

    Returns:
        int: Score of the best reachable terminal state from this position.
             +10 → AI wins | -10 → Human wins | 0 → Draw
    """
    # ── Terminal states ──────────────────────────────────────────────────────────
    if check_winner(board, ai_mark):
        return 10
    if check_winner(board, human_mark):
        return -10
    if board_full(board):
        return 0

    moves = available_moves(board)

    if is_maximizing:
        # AI's turn → maximize score
        best = -999
        for i in moves:
            board[i] = ai_mark                                   # try move
            score = minimax(board, False, ai_mark, human_mark)
            board[i] = str(i + 1)                                # undo move
            best = max(best, score)
        return best
    else:
        # Human's turn → minimize score
        best = 999
        for i in moves:
            board[i] = human_mark                                # try move
            score = minimax(board, True, ai_mark, human_mark)
            board[i] = str(i + 1)                                # undo move
            best = min(best, score)
        return best


def ai_move(board, ai_mark, human_mark):
    """
    Choose the best move for the AI using minimax.

    Args:
        board      : Current board state.
        ai_mark    : AI's mark (e.g. "O").
        human_mark : Human's mark (e.g. "X").

    Returns:
        int: Index (0-8) of the best move.
    """
    best_score = -999
    best_move  = None

    for i in available_moves(board):
        board[i] = ai_mark                                       # try move
        score    = minimax(board, False, ai_mark, human_mark)
        board[i] = str(i + 1)                                    # undo move
        if score > best_score:
            best_score = score
            best_move  = i

    return best_move
