# Gomoku AI

A computer player for Gomoku (five in a row on a 15×15 board) using pattern checks and Monte Carlo tree search. Built as coursework: the game engine and the minimax opponent were provided, and the player is mine.

## Two versions of the player

| File | What it is |
|---|---|
| `code/policies/submission.py` | My original player, unchanged |
| `code/policies/submission_improved.py` | A later version that builds on the original and overrides two methods |
| `code/compete_improved.py` | Runs the improved player against minimax |

Both take a winning move or block a line with the same pattern checks, then search for 250 rounds. They differ here:

| | `submission.py` | `submission_improved.py` |
|---|---|---|
| Scoring a simulation | By whose turn it was at the start of the simulation, so the result of the random game is not used | By who won the finished board |
| Moves the search considers | Every empty cell (up to 225) | Empty cells next to an existing stone |

## Results

100 games each against the provided minimax opponent:

| Version | Wins | Draws | Losses |
|---|---|---|---|
| Original | 42 | 29 | 29 |
| Scoring change only | 41 | 25 | 34 |
| Improved (both changes) | 44 | 33 | 23 |

The scoring change alone made no measurable difference. The improved version lost fewer games, but 100 is too few to rule out chance.

## Run it

```bash
pip install numpy scipy
cd code

# minimax (x) against the original player (o)
python compete.py

# minimax (x) against the improved player (o)
python compete_improved.py
```
