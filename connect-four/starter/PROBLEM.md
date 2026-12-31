# Connect Four

You get a board from the middle of a game, and it's your turn. Return the column to play, 0 to 6.

- If you can force a win, play the column that wins soonest.
- If you lose whatever you do, play the column that holds out longest.
- Otherwise, play any column that doesn't lose.

You have 2 seconds per call. On some boards the win is many moves away, and you aren't told how many.

`board.py` works, don't change it. Write `find_best_move` in `solver.py`.
Your code also gets boards that aren't in `test_solver.py`.
