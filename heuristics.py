"""Each heuristic scores a board from the view of player `me`."""
from board import SIZE

def mobility(b, me):
    """H1: my moves minus opponent's moves."""
    return len(b.moves(me)) - len(b.moves(1 - me))

def aggressive(b, me):
    """H2: punish opponent mobility twice as much."""
    return len(b.moves(me)) - 2 * len(b.moves(1 - me))

def center(b, me):
    """H3: mobility plus a bonus for staying near the centre."""
    mid = SIZE // 2
    dist = lambda p: abs(p[0] - mid) + abs(p[1] - mid)
    return mobility(b, me) + 0.5 * (dist(b.pos[1 - me]) - dist(b.pos[me]))

def reach(b, player, limit=3):
    """Number of free squares reachable within `limit` jumps (BFS)."""
    seen, frontier = set(), [b.pos[player]]
    for _ in range(limit):
        nxt = []
        for sq in frontier:
            for m in b.jumps_from(sq):
                if m not in seen:
                    seen.add(m)
                    nxt.append(m)
        frontier = nxt
    return len(seen)

def territory(b, me):
    """H4: difference in reachable area."""
    return reach(b, me) - reach(b, 1 - me)

HEURISTICS = {"mobility": mobility, "aggressive": aggressive,
              "center": center, "territory": territory}
