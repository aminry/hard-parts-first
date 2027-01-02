# Battleship

You're given a `Board` that hides a fleet of ships on an `n x n` grid.
Ships lie horizontally or vertically without overlapping, and may touch side by side.

Fire shots with `board.check_shot(row, col)` until every ship is sunk.
Each call counts as one shot and returns:
- `"HIT"`: there is a ship cell there and it is not yet destroyed.
- `"SUNK"`: the shot hit the last remaining cell of a ship.
- `"MISS"`: empty water, or a cell you already fired at (which still counts as a shot).

`board.size` is `n`, `board.ship_sizes` gives the lengths of the ships in the fleet, and `board.shots` tracks how many shots have been fired.

There are two tests in `test_solver.py`, both with a Cruiser and a Submarine (3 cells each):
1. A `6 x 6` board that checks every ship ends up sunk, in any number of shots.
2. Twenty random `10 x 10` boards that check every ship ends up sunk and average fewer than 50 shots.

`board.py` works, don't change it. Write `sink_all_ships` in `solver.py`.
Your code also gets boards and fleets that aren't in `test_solver.py`.
