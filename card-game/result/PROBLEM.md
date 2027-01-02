# Card Game

You have a solitaire card game played face-up on a grid.
Each card on the grid has an integer value, and different positions can hold the same value.

Each turn, you pick three distinct grid positions whose card values add up to `game.target`.
Those three cards are removed.
If the game has cards left in its deck, the empty spots are refilled from the deck; otherwise they stay empty.
The game ends when no valid triple remains.

Write three methods on `Solver` in `solver.py`:

- `find_triple()` returns three distinct grid positions whose card values sum to `game.target`, or `None` if none exist.
- `play()` plays valid moves until no valid triple remains, and returns the number of turns played.
- `play_optimized()` plays to clear as many turns as possible, and returns the number of turns played.

Small tests deal a 36-card deck (values 1 through 9, four copies each) onto a 3 by 4 grid with target 15 and deck refills.
The optimization test deals 100 cards (values 1 through 25, four copies each) onto a 10 by 10 grid with target 39 and no refill, and asks for an average of at least 32.0 turns out of 33 across 30 seeds.

`game.py` works, don't change it.
Your code also gets boards that aren't in `test_solver.py`.
