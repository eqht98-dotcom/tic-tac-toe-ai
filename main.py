"""
main.py
-------
Play Tic-Tac-Toe against the computer in the terminal.

  python main.py
  Choose a difficulty: 1 = easy (Random), 2 = medium (Heuristic), 3 = hard (Alpha-Beta)
  Choose X (you start) or O (computer starts), then type a cell number 0-8.
"""

from game import new_board, legal_moves, winner, other, play, show
from agents import RandomAgent, HeuristicAgent, AlphaBetaAgent

LEVELS = {"1": RandomAgent, "2": HeuristicAgent, "3": AlphaBetaAgent}


def play_game(ai, human):
    board, turn = new_board(), "X"
    while winner(board) is None:
        print("\n" + show(board) + "\n")
        if turn == human:
            try:
                move = int(input(f"Your move ({human}), cell 0-8: "))
            except ValueError:
                print("Please type a number.")
                continue
            if move not in legal_moves(board):
                print("That cell is not free.")
                continue
        else:
            move = ai.choose(board, turn)
            extra = f"  (searched {ai.nodes} positions)" if hasattr(ai, "nodes") else ""
            print(f"Computer ({turn}) plays {move}{extra}")
        board = play(board, move, turn)
        turn = other(turn)

    print("\n" + show(board) + "\n")
    w = winner(board)
    print("Draw!" if w == "draw" else ("You win!" if w == human else "Computer wins."))


def main():
    while True:
        level = input("\nDifficulty [1] easy  [2] medium  [3] hard  [q] quit > ").strip()
        if level.lower() == "q":
            break
        if level not in LEVELS:
            continue
        side = input("Play as [X] (you start) or [O]? ").strip().upper()
        play_game(LEVELS[level](), "O" if side == "O" else "X")


if __name__ == "__main__":
    main()
