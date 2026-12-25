"""Minimax with optional Alpha-Beta pruning."""
import random

WIN = 10_000

class Agent:
    def __init__(self, heuristic, depth=3, prune=True):
        self.h, self.depth, self.prune, self.nodes = heuristic, depth, prune, 0

    def choose(self, board):
        me = board.turn
        moves = board.moves()
        random.shuffle(moves)   # random tie-break, so games differ
        best, best_val = None, float("-inf")
        for m in moves:
            alpha = best_val if self.prune else float("-inf")
            val = self.search(board.play(m), self.depth - 1, alpha, float("inf"), me)
            if val > best_val:
                best, best_val = m, val
        return best

    def search(self, b, depth, alpha, beta, me):
        self.nodes += 1
        moves = b.moves()
        if not moves:   # side to move has lost; prefer faster wins
            return -(WIN + depth) if b.turn == me else WIN + depth
        if depth == 0:
            return self.h(b, me)
        maximizing = b.turn == me
        value = float("-inf") if maximizing else float("inf")
        for m in moves:
            child = self.search(b.play(m), depth - 1, alpha, beta, me)
            if maximizing:
                value = max(value, child)
                alpha = max(alpha, value)
            else:
                value = min(value, child)
                beta = min(beta, value)
            if self.prune and alpha >= beta:
                break
        return value
