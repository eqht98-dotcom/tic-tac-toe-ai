"""
evaluate.py
-----------
Tests the agents in three experiments.

1. Strength: every agent plays 1,000 games against Random and against Heuristic,
   half as X (first) and half as O (second). We count wins, draws and losses.
2. Perfect play: Minimax plays Minimax. Theory says Tic-Tac-Toe is always a draw.
3. Never loses: Alpha-Beta plays against EVERY possible sequence of opponent moves.
4. Efficiency: how many positions Minimax and Alpha-Beta search for the
   same move, and how long it takes. Both must choose the same move.

Run:  python evaluate.py
"""

import json
import time

from game import new_board, legal_moves, winner, other, play
from agents import RandomAgent, HeuristicAgent, MinimaxAgent, AlphaBetaAgent

GAMES = 1000


def play_match(agent_x, agent_o):
    """One game. Returns "X", "O" or "draw"."""
    board, turn = new_board(), "X"
    players = {"X": agent_x, "O": agent_o}
    while winner(board) is None:
        board = play(board, players[turn].choose(board, turn), turn)
        turn = other(turn)
    return winner(board)


def strength(make_agent, make_opponent, games=GAMES):
    """Agent vs opponent, half the games as X and half as O. Returns counts from the agent's view."""
    res = {"win": 0, "draw": 0, "loss": 0}
    for g in range(games):
        agent, opp = make_agent(g), make_opponent(10_000 + g)
        if g % 2 == 0:
            w, me = play_match(agent, opp), "X"
        else:
            w, me = play_match(opp, agent), "O"
        res["draw" if w == "draw" else ("win" if w == me else "loss")] += 1
    return res


def all_positions():
    """Every reachable, unfinished position (used to compare Minimax and Alpha-Beta)."""
    seen, stack = set(), [tuple(new_board())]
    while stack:
        b = stack.pop()
        if b in seen or winner(list(b)) is not None:
            continue
        seen.add(b)
        t = "X" if b.count("X") == b.count("O") else "O"
        for m in legal_moves(list(b)):
            stack.append(tuple(play(list(b), m, t)))
    return [list(b) for b in seen]


def exhaustive(agent, me):
    """Play the agent against every possible opponent strategy. Returns counts of results."""
    counts = {"win": 0, "draw": 0, "loss": 0}

    def explore(board, turn):
        w = winner(board)
        if w is not None:
            counts["draw" if w == "draw" else ("win" if w == me else "loss")] += 1
            return
        if turn == me:
            explore(play(board, agent.choose(board, me), me), other(turn))
        else:
            for m in legal_moves(board):            # the opponent tries everything
                explore(play(board, m, turn), other(turn))

    explore(new_board(), "X")
    return counts


def run():
    results = {}

    # ---- 1. Strength ----
    agents = {
        "Random": lambda s: RandomAgent(s),
        "Heuristic": lambda s: HeuristicAgent(s),
        "Alpha-Beta": lambda s: AlphaBetaAgent(),
    }
    opponents = {"Random": lambda s: RandomAgent(s), "Heuristic": lambda s: HeuristicAgent(s)}
    print(f"1. Strength ({GAMES} games each, half as X, half as O)")
    print(f"{'Agent':12s}{'Opponent':12s}{'Win':>8s}{'Draw':>8s}{'Loss':>8s}")
    results["strength"] = {}
    for an, a in agents.items():
        for on, o in opponents.items():
            r = strength(a, o)
            results["strength"][f"{an} vs {on}"] = r
            print(f"{an:12s}{on:12s}" + "".join(f"{r[k] / GAMES:>8.1%}" for k in ("win", "draw", "loss")))

    # ---- 2. Perfect play ----
    w = play_match(MinimaxAgent(), MinimaxAgent())
    results["minimax_vs_minimax"] = w
    print(f"\n2. Minimax vs Minimax: {w}")

    # ---- 3. Never loses ----
    print("\n3. Alpha-Beta against every possible opponent strategy")
    results["exhaustive"] = {}
    for me in ("X", "O"):
        c = exhaustive(AlphaBetaAgent(), me)
        results["exhaustive"][me] = c
        print(f"   playing {me}: {sum(c.values())} different games, "
              f"{c['win']} wins, {c['draw']} draws, {c['loss']} losses")

    # ---- 4. Efficiency on the empty board and on every position ----
    print("\n4. Efficiency")
    mm, ab = MinimaxAgent(), AlphaBetaAgent()
    b = new_board()
    t0 = time.perf_counter(); m1 = mm.choose(b, "X"); t_mm = time.perf_counter() - t0
    t0 = time.perf_counter(); m2 = ab.choose(b, "X"); t_ab = time.perf_counter() - t0
    first_mm_nodes, first_ab_nodes = mm.nodes, ab.nodes
    print(f"   First move:  Minimax {mm.nodes:,} positions in {t_mm:.2f}s, "
          f"Alpha-Beta {ab.nodes:,} positions in {t_ab:.3f}s (both play cell {m1}, same={m1 == m2})")

    positions = all_positions()
    same, n_mm, n_ab = 0, 0, 0
    for p in positions:
        t = "X" if p.count("X") == p.count("O") else "O"
        a, b2 = mm.choose(p, t), ab.choose(p, t)
        n_mm += mm.nodes
        n_ab += ab.nodes
        same += (a == b2)
    print(f"   All {len(positions):,} reachable positions: same move in {same:,} "
          f"({same / len(positions):.0%}); Alpha-Beta searched {n_ab / n_mm:.1%} of Minimax's positions")

    results["efficiency"] = {
        "first_move_cell": m1,
        "first_move_minimax_nodes": first_mm_nodes,
        "first_move_alphabeta_nodes": first_ab_nodes,
        "first_move_minimax_seconds": round(t_mm, 3),
        "first_move_alphabeta_seconds": round(t_ab, 4),
        "positions": len(positions),
        "same_move": same,
        "alphabeta_share_of_nodes": n_ab / n_mm,
    }
    with open("results.json", "w") as f:
        json.dump(results, f, indent=2)
    print("\nSaved results.json")



if __name__ == "__main__":
    run()
