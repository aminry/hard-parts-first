"""Solver for the Card Game."""


class Solver:
    def __init__(self, game):
        self.game = game

    def find_triple(self):
        """Return three distinct grid positions whose values sum to self.game.target, or None."""
        raise NotImplementedError

    def play(self):
        """Play valid moves until none remain, and return the number of turns played."""
        raise NotImplementedError

    def play_optimized(self):
        """Play to clear as many turns as possible, and return the number of turns played."""
        raise NotImplementedError
