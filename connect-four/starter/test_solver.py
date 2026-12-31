import unittest

from board import parse
from solver import find_best_move


class SolverTest(unittest.TestCase):
    def test_wins_now(self):
        board = parse("""
            Y Y . . . . .
            R R R . . . Y""")
        self.assertEqual(find_best_move(board, "R"), 3)

    def test_blocks(self):
        board = parse("""
            . . . . R . .
            Y Y Y . R . R""")
        self.assertEqual(find_best_move(board, "R"), 3)

    def test_wins_with_the_third_disc(self):
        board = parse("""
            . . . Y . Y .
            . . . R . R .""")
        self.assertEqual(find_best_move(board, "R"), 4)

    def test_wins_with_the_ninth_disc(self):
        board = parse("""
            . . . Y . . .
            . . . Y . . .
            . . . R . . .
            . . R R . . .
            . Y R Y . . .""")
        self.assertEqual(find_best_move(board, "R"), 2)


if __name__ == "__main__":
    unittest.main()
