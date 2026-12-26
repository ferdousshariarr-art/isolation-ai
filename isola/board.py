"""Isola: move one square in any direction, then block one free square."""
SIZE = 7
STEPS = [(r, c) for r in (-1, 0, 1) for c in (-1, 0, 1) if r or c]
SQUARES = [(r, c) for r in range(SIZE) for c in range(SIZE)]

class Board:
    def __init__(self, blocked=frozenset(), pos=((0, 3), (6, 3)), turn=0):
        self.blocked, self.pos, self.turn = blocked, pos, turn

    def free(self, sq):
        r, c = sq
        return (0 <= r < SIZE and 0 <= c < SIZE
                and sq not in self.blocked and sq not in self.pos)

    def neighbours(self, sq):
        return [(sq[0]+r, sq[1]+c) for r, c in STEPS if self.free((sq[0]+r, sq[1]+c))]

    def steps(self, player):
        return self.neighbours(self.pos[player])

    def step(self, to):
        pos = list(self.pos)
        pos[self.turn] = to
        return Board(self.blocked, tuple(pos), self.turn)

    def block(self, sq):
        return Board(self.blocked | {sq}, self.pos, 1 - self.turn)

    def moves(self):
        """AI moves as (to, block). To keep the search small, the AI only
        blocks squares next to the opponent."""
        result = []
        for to in self.steps(self.turn):
            after = self.step(to)
            targets = after.steps(1 - self.turn) or [s for s in SQUARES if after.free(s)][:1]
            result += [(to, b) for b in targets]
        return result

    def play(self, move):
        return self.step(move[0]).block(move[1])
