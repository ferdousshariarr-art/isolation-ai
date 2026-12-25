"""Isolation rules: 7x7 board, knight moves, visited squares get blocked."""
SIZE = 7
JUMPS = [(-2,-1),(-2,1),(-1,-2),(-1,2),(1,-2),(1,2),(2,-1),(2,1)]

class Board:
    def __init__(self, blocked=frozenset(), pos=(None, None), turn=0):
        self.blocked, self.pos, self.turn = blocked, pos, turn

    def moves(self, player=None):
        p = self.pos[self.turn if player is None else player]
        if p is None:   # first move: any free square
            return [(r, c) for r in range(SIZE) for c in range(SIZE)
                    if (r, c) not in self.blocked]
        return self.jumps_from(p)

    def jumps_from(self, square):
        r, c = square
        return [(r+dr, c+dc) for dr, dc in JUMPS
                if 0 <= r+dr < SIZE and 0 <= c+dc < SIZE
                and (r+dr, c+dc) not in self.blocked]

    def play(self, move):
        pos = list(self.pos)
        pos[self.turn] = move
        return Board(self.blocked | {move}, tuple(pos), 1 - self.turn)

    def show(self):
        print("\n   " + " ".join(map(str, range(SIZE))))
        for r in range(SIZE):
            row = ["A" if self.pos[0] == (r, c) else
                   "B" if self.pos[1] == (r, c) else
                   "#" if (r, c) in self.blocked else "." for c in range(SIZE)]
            print(f"{r}  " + " ".join(row))
