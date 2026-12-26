"""Each heuristic scores a board from the view of player `me`."""
from board import SIZE

def mobility(b, me):
    """H1: my possible steps minus opponent's."""
    return len(b.steps(me)) - len(b.steps(1 - me))

def aggressive(b, me):
    """H2: opponent's freedom counts twice."""
    return len(b.steps(me)) - 2 * len(b.steps(1 - me))

def center(b, me):
    """H3: mobility plus a bonus for staying near the centre."""
    mid = SIZE // 2
    dist = lambda p: max(abs(p[0] - mid), abs(p[1] - mid))
    return mobility(b, me) + 0.5 * (dist(b.pos[1 - me]) - dist(b.pos[me]))

def reach(b, player, limit=3):
    """Free squares reachable within `limit` steps (BFS)."""
    seen, frontier = set(), [b.pos[player]]
    for _ in range(limit):
        nxt = []
        for sq in frontier:
            for n in b.neighbours(sq):
                if n not in seen:
                    seen.add(n)
                    nxt.append(n)
        frontier = nxt
    return len(seen)

def territory(b, me):
    """H4: difference in reachable area."""
    return reach(b, me) - reach(b, 1 - me)

HEURISTICS = {"mobility": mobility, "aggressive": aggressive,
              "center": center, "territory": territory}
