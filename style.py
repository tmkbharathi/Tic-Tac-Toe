"""
style.py — Colors, ANSI styling, and terminal utilities for Tic-Tac-Toe
========================================================================
All styling constants and display-related helpers live here.
Import this module wherever colors or terminal control is needed.
"""

import os
import sys


# ─── ANSI Color Constants ────────────────────────────────────────────────────────
class Color:
    RESET   = "\033[0m"
    BOLD    = "\033[1m"
    DIM     = "\033[2m"
    RED     = "\033[91m"
    BLUE    = "\033[94m"
    GREEN   = "\033[92m"
    YELLOW  = "\033[93m"
    CYAN    = "\033[96m"
    MAGENTA = "\033[95m"
    WHITE   = "\033[97m"


# ─── Windows ANSI Fix ────────────────────────────────────────────────────────────
# Windows < 10 does not support ANSI color codes by default.
# This enables it. On Linux / macOS this is skipped automatically.
def enable_windows_ansi():
    if sys.platform == "win32":
        import ctypes
        kernel32 = ctypes.windll.kernel32
        kernel32.SetConsoleMode(kernel32.GetStdHandle(-11), 7)


# ─── Terminal Utilities ──────────────────────────────────────────────────────────
def clear():
    """Clear the terminal screen (cross-platform)."""
    os.system("cls" if sys.platform == "win32" else "clear")


def print_banner():
    """Print the game title banner."""
    banner = f"""
{Color.CYAN}{Color.BOLD}
╔══════════════════════════════════════╗
║          TIC  -  TAC  -  TOE         ║
╚══════════════════════════════════════╝{Color.RESET}
"""
    print(banner)


def print_scores(scores, p1, p2):
    """Print the current score line for both players and draws."""
    print(
        f"  {Color.YELLOW}Scores ▸{Color.RESET}  "
        f"{Color.RED}{p1}{Color.RESET}: {scores[p1]}  │  "
        f"{Color.BLUE}{p2}{Color.RESET}: {scores[p2]}  │  "
        f"Draws: {scores['Draw']}"
    )
    print()
