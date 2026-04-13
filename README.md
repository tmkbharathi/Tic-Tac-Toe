# 🎮 Tic-Tac-Toe — Python CLI Game

![Tic-Tac-Toe CLI Social Preview](file:///C:/Users/Manikanda%20Bharathi/.gemini/antigravity/brain/d3a13bb2-de1c-4005-8947-082af285a4bc/tic_tac_toe_preview_1776095491736.png)

A professional-grade, modular **Tic-Tac-Toe** game built in pure Python. Play against a friend locally or challenge an **AI engine** that ranges from a casual challenge to a mathematically unbeatable opponent.

---

## 📋 Table of Contents

- [Features](#-features)
- [Requirements](#-requirements)
- [How to Run](#-how-to-run)
- [Game Modes & Difficulty](#-game-modes--difficulty)
- [Controls & Shortcuts](#-controls--shortcuts)
- [AI — How it Works](#-ai--how-it-works)
- [Architecture](#-architecture)
- [Technical Details](#-technical-details)

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| **Multi-Difficulty AI** | Choose between **Easy** (Random) and **Hard** (Unbeatable Minimax) |
| **Undo System** | Mistake? No problem. Type `u` to undo your last move |
| **Symbol Selection** | Choose to play as **X** (goes first) or **O** (goes second) |
| **Unbeatable AI** | Hard mode uses Minimax with depth-aware scoring — it never loses |
| **Color-coded UI** | High-contrast ANSI colors for markers, scores, and banners |
| **Cross-Platform** | Robust support for Windows (ANSI/UTF-8 fix), macOS, and Linux |
| **Modular Design** | Built with SRP (Single Responsibility Principle) for clean code |

---

## 📦 Requirements

- **Python 3.6 or higher**
- No third-party libraries needed (`random`, `os`, `sys`, `io`, `ctypes` only).

---

## 🚀 How to Run

```bash
# Clone or navigate to the project
cd TIC_TAC_TOE

# Start the game
python tictactoe.py
```

---

## 🕹️ Game Modes & Difficulty

### 1. 2 Players (Local)
Take turns with a friend on the same keyboard. Player 1 is Red (X) and Player 2 is Blue (O).

### 2. vs Computer (AI)
Choose your challenge level:
- **Easy:** The AI plays mostly randomly but will take a win if it sees one.
- **Hard:** The AI calculates every possible outcome. It is impossible to beat; the best result is a draw.

---

## ⌨️ Controls & Shortcuts

| Input | Action |
|-------|--------|
| `1` – `9` | Place your mark on the corresponding board cell |
| `u` / `undo` | **Undo last move**. (VS AI, this reverts both your move and the AI's move) |
| `q` / `quit` | Exit the current game session immediately |
| `y` / `n` | Continue playing or exit after a round |

---

## 🤖 AI — How it Works

### Hard Mode (Minimax Engine)
The AI uses the **Minimax Algorithm** with two key optimizations:
1.  **Depth-Awareness:** The AI prefers faster wins and tries to delay losses as long as possible.
2.  **Move Randomization:** If multiple moves are equally "perfect," the AI chooses one at random to feel less deterministic.

### Easy Mode (Random/Heuristic)
The Easy AI prioritizes an immediate win if available. Otherwise, it picks a random empty cell to give the human player a fun, casual experience.

---

## 🏗️ Architecture

The project is strictly modular, separating logic from display:

```text
TIC_TAC_TOE/
├── tictactoe.py    ← Entry point: Environment setup & bootstrap
├── game.py         ← Game Session: Mode/Diff selection, Round loop, Undo logic
├── board.py        ← Board Rules: State management, Win/Draw detection
├── ai.py           ← AI Engine: Minimax logic, move selection
├── user_input.py   ← Input Handling: Sanitization, validation, shortcuts
└── style.py        ← Aesthetics: ANSI colors, terminal clearing, banners
```

---

## 🔧 Technical Details

- **Windows Compatibility:** Automatically detects Windows terminals and enables ANSI support via `ctypes`. Reconfigures `stdout` to UTF-8 to support Unicode grid lines.
- **History Tracking:** Uses a stack-based history to allow infinite undo/redo within a single round.
- **Imposter Protection:** Prevents users from naming themselves "Computer" to ensure turn-logic remains bulletproof.

---

## 📝 License

This project is open-source and free to use for educational purposes.
