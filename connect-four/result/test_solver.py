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

    def test_fills_the_gap(self):
        board = parse("""
            . . . Y . Y .
            . . . R . R .""")
        self.assertEqual(find_best_move(board, "R"), 4)

    def test_finishes_the_win(self):
        board = parse("""
            . . . Y Y Y .
            . . . R R R .""")
        self.assertIn(find_best_move(board, "R"), (2, 6))

    def test_blocks_a_loss_that_is_far_away(self):
        board = parse("""
            . R . . . . .
            . R . . . Y .
            . R R . . Y Y""")
        self.assertEqual(find_best_move(board, "Y"), 1)

    def test_wins_nine_discs_away(self):
        board = parse("""
            . . . Y . . .
            . . . Y . . .
            . . . R . . .
            . . R R . . .
            . Y R Y . . .""")
        self.assertEqual(find_best_move(board, "R"), 2)

    def test_plays_column_1_here(self):
        board = parse("""
            . . R R . . .
            . . Y Y Y R .""")
        self.assertEqual(find_best_move(board, "R"), 1)

    def test_board_is_unchanged_when_out_of_time(self):
        board = parse("""
            . . R R . . .
            . . Y Y Y R .""")
        before = [list(column) for column in board]
        find_best_move(board, "R", seconds=0.001)
        self.assertEqual(board, before)


if __name__ == "__main__":
    unittest.main()
