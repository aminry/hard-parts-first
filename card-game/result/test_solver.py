"""Tests for Solver."""
import unittest
from game import CardGame
from solver import Solver


class TestSolver(unittest.TestCase):
    def test_find_triple_basic(self):
        game = CardGame({(0, 0): 2, (0, 1): 5, (0, 2): 8, (0, 3): 1}, target=15)
        triple = Solver(game).find_triple()
        self.assertIsNotNone(triple)
        self.assertEqual(len(set(triple)), 3)
        grid = game.get_grid()
        self.assertEqual(sum(grid[p] for p in triple), 15)

    def test_find_triple_none(self):
        game = CardGame({(0, 0): 1, (0, 1): 2, (0, 2): 3}, target=15)
        self.assertIsNone(Solver(game).find_triple())

    def test_play_small_deck(self):
        game = CardGame.small_deck(seed=0)
        turns = Solver(game).play()
        self.assertGreaterEqual(turns, 1)
        self.assertFalse(game.has_valid_triple())

    def test_optimization_100_cards(self):
        scores = [Solver(CardGame.optimization_deck(seed)).play_optimized() for seed in range(30)]
        avg = sum(scores) / len(scores)
        self.assertGreaterEqual(avg, 32.0, f"average {avg:.2f} is below 32.0")


if __name__ == "__main__":
    unittest.main()
