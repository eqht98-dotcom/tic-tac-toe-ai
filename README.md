# Tic-Tac-Toe AI — CSC 387 Project

A Tic-Tac-Toe agent that never loses, built with **Minimax** and **Alpha-Beta pruning**,
compared against a random player and a rule-based player.

## Files
| File | Purpose |
|---|---|
| `game.py` | Board, legal moves, winner check |
| `agents.py` | Random, Heuristic (rules), Minimax, Alpha-Beta agents |
| `evaluate.py` | Strength tests, exhaustive never-lose test, Minimax vs Alpha-Beta efficiency |
| `main.py` | Play against the computer in the terminal (3 difficulty levels) |
| `docs/index.html` | Web version, English or Arabic, no install needed: https://eqht98-dotcom.github.io/tic-tac-toe-ai/ |

## Run
```bash
python evaluate.py     # experiments (about 30 seconds), writes results.json
python main.py         # play
```
No libraries needed: standard Python 3 only.

## Results
**Strength** (1,000 games each, half as X and half as O):

| Agent | vs Random (W / D / L) | vs Heuristic (W / D / L) |
|---|---|---|
| Random | 42% / 14% / 44% | 1% / 10% / 89% |
| Heuristic | 91% / 8% / 0.3% | 0% / 100% / 0% |
| Alpha-Beta | 91% / 9% / **0%** | 0% / 100% / **0%** |

**Never loses:** against every possible opponent strategy, Alpha-Beta loses 0 of 73 games as X and 0 of 569 games as O.

**Efficiency:** for the first move, Minimax searches 549,945 positions and Alpha-Beta 20,865 (26× fewer).
Over all 4,520 reachable positions both choose the same move every time, and Alpha-Beta searches 14% of the positions Minimax does.

## Reference
S. Russell and P. Norvig. *Artificial Intelligence: A Modern Approach*, 4th ed. Pearson, 2020. Chapter 5: Adversarial Search and Games.
