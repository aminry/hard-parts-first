"""Game engine for the Card Game interview problem."""
import random


class CardGame:
    """Solitaire card game: remove three positions whose values sum to `target`."""

    def __init__(self, grid, target=15, deck=None):
        self._grid = dict(grid)
        self.target = target
        self._deck = list(deck) if deck else []
        self.turns = 0

    @classmethod
    def from_list(cls, cards, rows, cols, target=15):
        assert len(cards) == rows * cols
        grid = {(r, c): cards[r * cols + c] for r in range(rows) for c in range(cols)}
        return cls(grid, target=target, deck=[])

    @classmethod
    def small_deck(cls, seed=0):
        """36-card deck (values 1..9, four suits each) dealt into a 3x4 grid, target 15."""
        rng = random.Random(seed)
        deck = [v for v in range(1, 10) for _ in range(4)]
        rng.shuffle(deck)
        grid = {(r, c): deck.pop() for r in range(3) for c in range(4)}
        return cls(grid, target=15, deck=deck)

    @classmethod
    def optimization_deck(cls, seed=0):
        """100-card deck (values 1..25, four suits each) on a 10x10 grid, target 39, no refill."""
        rng = random.Random(seed)
        deck = [v for v in range(1, 26) for _ in range(4)]
        rng.shuffle(deck)
        return cls.from_list(deck, 10, 10, target=39)

    def get_grid(self):
        return dict(self._grid)

    def play_move(self, p1, p2, p3):
        if len({p1, p2, p3}) != 3:
            raise ValueError(f"positions must be distinct: {(p1, p2, p3)}")
        for p in (p1, p2, p3):
            if p not in self._grid:
                raise ValueError(f"invalid or empty position: {p}")
        vals = (self._grid[p1], self._grid[p2], self._grid[p3])
        if sum(vals) != self.target:
            raise ValueError(f"values {vals} sum to {sum(vals)}, expected {self.target}")
        for p in (p1, p2, p3):
            if self._deck:
                self._grid[p] = self._deck.pop()
            else:
                del self._grid[p]
        self.turns += 1

    def has_valid_triple(self):
        vals = list(self._grid.values())
        n = len(vals)
        for i in range(n):
            seen = set()
            need_pair = self.target - vals[i]
            for j in range(i + 1, n):
                if need_pair - vals[j] in seen:
                    return True
                seen.add(vals[j])
        return False
