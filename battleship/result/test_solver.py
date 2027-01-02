import unittest

from board import Board, random_board
from solver import sink_all_ships


class SolverTest(unittest.TestCase):
    def test_correctness_6x6(self):
        cruiser = [(1, 1), (1, 2), (1, 3)]
        submarine = [(3, 4), (4, 4), (5, 4)]
        board = Board(6, [cruiser, submarine])
        sink_all_ships(board)
        self.assertTrue(board.all_sunk())

    def test_efficiency_10x10(self):
        total_shots = 0
        games = 20
        for seed in range(games):
            board = random_board(10, (3, 3), seed=100 + seed)
            sink_all_ships(board)
            self.assertTrue(board.all_sunk(), f"ships still alive on seed {100 + seed}")
            total_shots += board.shots
        avg = total_shots / games
        self.assertLess(avg, 50, f"average shots {avg:.2f} is not under 50")


if __name__ == "__main__":
    unittest.main()
