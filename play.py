"""Human vs AI. Results are saved to human_results.csv."""
import csv
from board import Board
from ai import Agent
from heuristics import HEURISTICS

def ask_move(board):
    legal = board.moves()
    print("Legal moves:", "  ".join(f"{r}{c}" for r, c in legal))
    while True:
        s = input("Your move (row then column, e.g. 23): ").strip()
        for r, c in legal:
            if s == f"{r}{c}":
                return (r, c)
        print("Invalid move.")

def main():
    player = input("Your name: ").strip()
    names = list(HEURISTICS)
    name = ""
    while name not in names:
        name = input(f"Opponent {names}: ").strip()
    human = 0 if input("Move first? (y/n): ").lower() == "y" else 1
    agent, board = Agent(HEURISTICS[name], depth=3), Board()
    while board.moves():
        board.show()
        print("You are", "AB"[human])
        if board.turn == human:
            move = ask_move(board)
        else:
            move = agent.choose(board)
            print("AI plays", f"{move[0]}{move[1]}")
        board = board.play(move)
    board.show()
    result = "human" if 1 - board.turn == human else "AI"
    print("Winner:", result)
    with open("human_results.csv", "a", newline="") as f:
        csv.writer(f).writerow([player, name, "first" if human == 0 else "second", result])

if __name__ == "__main__":
    main()
