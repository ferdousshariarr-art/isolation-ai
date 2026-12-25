"""Round robin: every heuristic pair plays 100 AI-vs-AI games."""
import csv, random, time
from itertools import combinations
from board import Board
from ai import Agent
from heuristics import HEURISTICS

GAMES, DEPTH, SEED = 100, 3, 42

def play_game(first, second, opening):
    board = Board().play(opening[0]).play(opening[1])
    agents = (first, second)
    while board.moves():
        board = board.play(agents[board.turn].choose(board))
    return 1 - board.turn   # index of the winner

def main():
    random.seed(SEED)
    squares = [(r, c) for r in range(7) for c in range(7)]
    total = {n: 0 for n in HEURISTICS}
    rows, start = [], time.time()
    for a, b in combinations(HEURISTICS, 2):
        wins = {a: 0, b: 0}
        for g in range(GAMES):
            if g % 2 == 0:   # each opening is played twice, sides swapped
                opening = random.sample(squares, 2)
            names = (a, b) if g % 2 == 0 else (b, a)
            agents = [Agent(HEURISTICS[n], DEPTH) for n in names]
            wins[names[play_game(*agents, opening)]] += 1
        ratio = wins[a] / wins[b] if wins[b] else float("inf")
        rows.append([a, b, wins[a], wins[b], round(ratio, 2)])
        total[a] += wins[a]
        total[b] += wins[b]
        print(f"{a} {wins[a]} - {wins[b]} {b}")
    with open("results.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["agent_A", "agent_B", "A_wins", "B_wins", "A_B_ratio"])
        w.writerows(rows)
    games_each = GAMES * (len(HEURISTICS) - 1)
    for n, t in sorted(total.items(), key=lambda x: -x[1]):
        print(f"{n}: {t}/{games_each} wins ({100*t/games_each:.1f}%)")
    print(f"Time: {time.time()-start:.0f} s")

if __name__ == "__main__":
    main()
