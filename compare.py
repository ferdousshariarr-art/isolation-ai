"""Minimax vs Alpha-Beta: how many nodes does each search?"""
from board import Board
from ai import Agent
from heuristics import mobility

board = Board().play((3, 3)).play((0, 0))
for depth in (3, 4, 5):
    for prune in (False, True):
        agent = Agent(mobility, depth, prune)
        agent.choose(board)
        print(depth, "alpha-beta" if prune else "minimax", agent.nodes)
