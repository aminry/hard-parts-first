"""Battleship board simulator."""
import random


class Board:
    """Hides a fleet of ships on an n x n grid and answers check_shot(row, col)."""

    def __init__(self, size, ships):
        self.size = size
        self._ships = [set(ship) for ship in ships]
        self.ship_sizes = tuple(len(ship) for ship in self._ships)
        self._hits = [set() for _ in self._ships]
        self._fired = set()
        self.shots = 0

    def check_shot(self, row, col):
        if not (0 <= row < self.size and 0 <= col < self.size):
            raise ValueError(f"Shot out of bounds: ({row}, {col})")
        self.shots += 1
        cell = (row, col)
        if cell in self._fired:
            return "MISS"
        self._fired.add(cell)
        for ship, hits in zip(self._ships, self._hits):
            if cell in ship:
                hits.add(cell)
                return "SUNK" if hits == ship else "HIT"
        return "MISS"

    def all_sunk(self):
        return all(hits == ship for hits, ship in zip(self._hits, self._ships))


def random_board(size, ship_sizes=(3, 3), seed=None):
    rng = random.Random(seed) if seed is not None else random.Random()
    ships = []
    occupied = set()
    for length in ship_sizes:
        while True:
            if rng.choice((True, False)):
                r = rng.randrange(size)
                c = rng.randrange(size - length + 1)
                cells = {(r, c + i) for i in range(length)}
            else:
                r = rng.randrange(size - length + 1)
                c = rng.randrange(size)
                cells = {(r + i, c) for i in range(length)}
            if not (cells & occupied):
                ships.append(cells)
                occupied |= cells
                break
    return Board(size, ships)
