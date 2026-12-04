"""
agents.py
---------
Four players ("agents") that share one interface:

    agent.choose(board, player) -> index of the cell to play

1. RandomAgent    - picks any empty cell (baseline, no intelligence).
2. HeuristicAgent - simple human-like rules: win, block, centre, corner.
3. MinimaxAgent   - searches the whole game tree; never loses.
4. AlphaBetaAgent - same decisions as Minimax, but skips branches that
                    cannot change the result, so it searches far fewer positions.
"""

import random

from game import legal_moves, winner, other, play, LINES, EMPTY


class RandomAgent:
    name = "Random"

    def __init__(self, seed=None):
        self.rng = random.Random(seed)

    def choose(self, board, player):
        return self.rng.choice(legal_moves(board))


class HeuristicAgent:
    """Rules a beginner might follow, in order of priority."""
    name = "Heuristic"

    def __init__(self, seed=None):
        self.rng = random.Random(seed)

    def choose(self, board, player):
        moves = legal_moves(board)
        # 1. Win now if possible.  2. Otherwise block the opponent's win.
        for who in (player, other(player)):
            for m in moves:
                if winner(play(board, m, who)) == who:
                    return m
        # 3. Take the centre.  4. Take a corner.  5. Anything else.
        if 4 in moves:
            return 4
        corners = [m for m in moves if m in (0, 2, 6, 8)]
        return self.rng.choice(corners or moves)


class MinimaxAgent:
    """
    Minimax search.
    Score of a finished game from the agent's point of view:
        win  = +10 - depth   (winning sooner is better)
        loss = depth - 10    (losing later is better)
        draw = 0
    The agent picks the move with the highest score, assuming the opponent
    always picks the move with the LOWEST score (i.e. plays perfectly).
    """
    name = "Minimax"

    def __init__(self):
        self.nodes = 0          # positions examined (to compare with Alpha-Beta)

    def choose(self, board, player):
        self.nodes = 0
        best_score, best_move = -float("inf"), None
        for m in legal_moves(board):
            s = self.minimax(play(board, m, player), other(player), player, 1)
            if s > best_score:                      # first best move wins ties
                best_score, best_move = s, m
        return best_move

    def minimax(self, board, turn, me, depth):
        self.nodes += 1
        w = winner(board)
        if w == me:
            return 10 - depth
        if w == other(me):
            return depth - 10
        if w == "draw":
            return 0
        scores = [self.minimax(play(board, m, turn), other(turn), me, depth + 1)
                  for m in legal_moves(board)]
        return max(scores) if turn == me else min(scores)


class AlphaBetaAgent(MinimaxAgent):
    """
    Minimax with alpha-beta pruning.
      alpha = best score the agent (MAX) is already guaranteed
      beta  = best score the opponent (MIN) is already guaranteed
    If alpha >= beta, the rest of this branch cannot change the decision,
    so we stop searching it ("prune").
    """
    name = "Alpha-Beta"

    def choose(self, board, player):
        self.nodes = 0
        best_score, best_move = -float("inf"), None
        alpha, beta = -float("inf"), float("inf")
        for m in legal_moves(board):
            s = self.alphabeta(play(board, m, player), other(player), player, 1, alpha, beta)
            if s > best_score:
                best_score, best_move = s, m
            alpha = max(alpha, best_score)
        return best_move

    def alphabeta(self, board, turn, me, depth, alpha, beta):
        self.nodes += 1
        w = winner(board)
        if w == me:
            return 10 - depth
        if w == other(me):
            return depth - 10
        if w == "draw":
            return 0
        if turn == me:                              # MAX: the agent's turn
            value = -float("inf")
            for m in legal_moves(board):
                value = max(value, self.alphabeta(play(board, m, turn), other(turn), me, depth + 1, alpha, beta))
                alpha = max(alpha, value)
                if alpha >= beta:
                    break                           # prune
            return value
        else:                                       # MIN: the opponent's turn
            value = float("inf")
            for m in legal_moves(board):
                value = min(value, self.alphabeta(play(board, m, turn), other(turn), me, depth + 1, alpha, beta))
                beta = min(beta, value)
                if alpha >= beta:
                    break                           # prune
            return value
