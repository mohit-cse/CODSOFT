# AI Tic Tac Toe (minimal replica)

This is a minimal re-implementation inspired by the `akshatjha01/CODSOFT` repo: an AI-powered Tic Tac Toe game using the Minimax algorithm.

Features
- Human vs AI (CLI)
- Minimax algorithm for optimal AI moves
- Win/draw detection and input validation

Requirements
- Python 3.8+

How to run

Run the CLI:

```bash
python -m tictactoe.cli
```

Or run the module file directly:

```bash
python tictactoe/cli.py
```

Run tests:

```bash
# from the workspace root (/Users/mohit/Desktop/CODSOFT)
pytest -q
```

Files
- `tictactoe/game.py` — game logic and win detection
- `tictactoe/ai.py` — minimax AI and move selection
- `tictactoe/cli.py` — small command-line UI
- `tests/test_game.py` — unit tests for core behavior
