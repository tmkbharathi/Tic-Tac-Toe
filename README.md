# 🎮 Tic-Tac-Toe — Python CLI Game

A feature-rich, colorful **command-line Tic-Tac-Toe** game built in pure Python.  
Play against a friend locally, or challenge an **unbeatable AI** powered by the Minimax algorithm.

---

## 📋 Table of Contents

- [Features](#-features)
- [Requirements](#-requirements)
- [How to Run](#-how-to-run)
- [How to Play](#-how-to-play)
- [Game Modes](#-game-modes)
- [AI — How it Works](#-ai--how-it-works)
- [Board Layout](#-board-layout)
- [Controls](#-controls)
- [Score Tracking](#-score-tracking)
- [Architecture](#-architecture)
- [Module Responsibilities](#-module-responsibilities)
- [Technical Details](#-technical-details)

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| **Two Game Modes** | 2-Player local hotseat OR single-player vs AI |
| **Unbeatable AI** | Minimax algorithm — the AI never loses |
| **Color-coded Board** | X in red, O in blue, empty cells dimmed |
| **Custom Player Names** | Both players can enter their own names |
| **Persistent Score Tracking** | Wins and draws tracked across all rounds in a session |
| **Play Again Loop** | Replay as many rounds as you want without restarting |
| **Input Validation** | Invalid or occupied cell inputs are caught with clear messages |
| **Quit Anytime** | Type `q`, `quit`, or `exit` at any move prompt to exit |
| **Windows ANSI Support** | Automatically enables ANSI colors on Windows < 10 |
| **UTF-8 Safe Output** | Forces UTF-8 stdout so box-drawing characters render correctly |
| **Cross-Platform** | Works on Windows, macOS, and Linux |
| **No Dependencies** | Uses only the Python standard library — no `pip install` needed |

---

## 📦 Requirements

- **Python 3.6 or higher**
- No third-party libraries required

Check your Python version:
```bash
python --version
```

---

## 🚀 How to Run

```bash
# Navigate to the project folder
cd TIC_TAC_TOE

# Run the game
python tictactoe.py
```

> On some systems you may need to use `python3` instead of `python`.

---

## 🕹️ How to Play

1. **Choose a mode** — `1` for 2-player, `2` to play against the AI
2. **Enter player names** — Press Enter to use defaults (`Player 1` / `Player 2`)
3. **Take turns** — Enter a number `1–9` to place your mark on the board
4. **Win** — Get three of your marks in a row (horizontal, vertical, or diagonal)
5. **Draw** — All 9 cells filled with no winner
6. **After each game** — Choose to play again (`y`) or exit (`n`) to see final scores

---

## 🎯 Game Modes

### Mode 1 — 2 Players (Local Hotseat)
- Both players take turns on the same keyboard
- Player 1 is always **X** (red), Player 2 is always **O** (blue)
- Custom names are supported for both players

### Mode 2 — vs Computer (AI)
- You play as **X**, the Computer plays as **O**
- The AI uses the **Minimax algorithm** and is completely unbeatable
- Best achievable result against the AI: a **draw**

---

## 🤖 AI — How it Works

The AI uses the classic **Minimax algorithm** — a decision-making algorithm for two-player zero-sum games.

### Core Idea
- **Maximizer** → AI tries to maximize its score
- **Minimizer** → Human tries to minimize the AI's score

### Terminal Scores
| Outcome | Score |
|---------|-------|
| AI wins | `+10` |
| Human wins | `-10` |
| Draw | `0` |

### How Minimax Decides
1. Simulate every possible future move recursively
2. At AI turns → pick the move with the **highest** score
3. At human turns → pick the move with the **lowest** score
4. Bubble scores back up to the root and return the best move

### Result
The AI evaluates **every possible game state** — it never misses a winning move or fails to block a human win. It is **impossible to beat**.

---

## 🗺️ Board Layout

Cells are numbered **1–9**, left to right, top to bottom:

```
  1 │ 2 │ 3
 ───┼───┼───
  4 │ 5 │ 6
 ───┼───┼───
  7 │ 8 │ 9
```

**Win combinations** (8 total):

| Type | Combinations |
|------|-------------|
| Rows | 1-2-3, 4-5-6, 7-8-9 |
| Columns | 1-4-7, 2-5-8, 3-6-9 |
| Diagonals | 1-5-9, 3-5-7 |

---

## ⌨️ Controls

| Input | Action |
|-------|--------|
| `1` – `9` | Place your mark on the corresponding cell |
| `q` / `quit` / `exit` | Quit the game at any move prompt |
| `Ctrl+C` | Force-quit (handled gracefully) |
| `y` / `yes` | Play another round |
| `n` / any other key | Exit and show final scores |

---

## 📊 Score Tracking

Scores are tracked throughout the entire session across all rounds:

```
  Scores ▸  Player 1: 2  │  Player 2: 1  │  Draws: 1
```

- Each **win** adds 1 point to the winner
- **Draws** are counted separately
- Scores are shown at the start of every round and on the final exit screen

---

## 🏗️ Architecture

The project is structured using the **Single Responsibility Principle** — each file has exactly one job.

```
TIC_TAC_TOE/
├── tictactoe.py    ← Entry point — bootstraps and starts the game
├── game.py         ← Game session: mode selection, player setup, round loop
├── board.py        ← Board state, rendering, win/draw detection
├── user_input.py   ← Player keyboard input and validation
├── ai.py           ← Minimax AI engine and move selector
├── style.py        ← ANSI colors, banner, score display, terminal utilities
├── README.md       ← Project documentation
└── .gitignore      ← Git ignore rules
```

### Dependency Flow

```
tictactoe.py
    └── game.py
          ├── board.py  ◄──── ai.py  (ai reuses board logic — no duplication)
          ├── ai.py
          ├── user_input.py
          └── style.py
                └── (base layer — no internal dependencies)
```

---

## 📂 Module Responsibilities

| File | Single Responsibility | Key Contents |
|------|-----------------------|-------------|
| `tictactoe.py` | Entry point | `main()` — UTF-8 setup, ANSI fix, starts `game.run()` |
| `game.py` | Game session flow | `choose_mode()`, `setup_players()`, `play_round()`, `run()` |
| `board.py` | Board logic & rules | `make_board()`, `render_board()`, `check_winner()`, `board_full()`, `available_moves()` |
| `user_input.py` | Human input | `prompt()`, `get_move()` |
| `ai.py` | AI decision making | `minimax()`, `ai_move()` |
| `style.py` | Display & colors | `Color`, `enable_windows_ansi()`, `clear()`, `print_banner()`, `print_scores()` |

---

## 🔧 Technical Details

### Standard Library Modules Used

| Module | Used In | Purpose |
|--------|---------|---------|
| `os` | `style.py` | Cross-platform screen clearing |
| `sys` | Multiple | Platform detection, stdout reconfiguration, exit handling |
| `io` | `tictactoe.py` | UTF-8 stdout wrapping for Windows |
| `ctypes` | `style.py` | Windows ANSI mode activation via `SetConsoleMode` |

### Windows Compatibility

**ANSI Colors (`enable_windows_ansi`):**  
Windows versions older than 10 do not support ANSI escape codes by default.  
`enable_windows_ansi()` calls the Windows API to enable them.  
On Linux and macOS the function is a **no-op** (skipped automatically via `sys.platform`).

**UTF-8 Output:**  
Windows terminals default to CP1252 encoding which cannot render Unicode box-drawing characters.  
`tictactoe.py` reconfigures `sys.stdout` to UTF-8 at startup if needed.

### Color Scheme

| Element | Color |
|---------|-------|
| Banner | Cyan + Bold |
| Player X / X cells | Red + Bold |
| Player O / O cells | Blue + Bold |
| Empty cells | Dimmed white |
| Score label | Yellow |
| AI message | Magenta |
| Win message | Red or Blue (matching winner) |
| Draw message | Yellow + Bold |
| Error messages | Red |
| Final scores | Green + Bold |

---

## 💡 Strategy Tips

- **Center cell (5)** is the strongest opening move
- Against the AI, always take the center first — it gives the best chance of a draw
- In 2-player mode, **corners are powerful** — two corners can create a fork (two ways to win at once)
- The AI is unbeatable — the best outcome for a human playing perfectly is a **draw**

---

## 📝 License

This project is open-source and free to use for educational purposes.
