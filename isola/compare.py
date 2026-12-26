"""Minimax vs Alpha-Beta: how many nodes does each search?"""
from board import Board
from ai import Agent
from heuristics import mobility

for depth in (2, 3):
    for prune in (False, True):
        agent = Agent(mobility, depth, prune)
        agent.choose(Board())
        print(depth, "alpha-beta" if prune else "minimax", agent.nodes)
