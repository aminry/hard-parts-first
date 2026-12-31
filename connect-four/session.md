# The session

Recorded with Gemini Helium on 2026-12-31. The prompts and the answers are exactly as they were, mistakes included. If you send the same prompts, you'll get something close to it, not a copy.

## 1. Ask

**Prompt**

```text
Read PROBLEM.md and the code. What are our options, simplest first? No code yet.
```

**The agent**, after 15 seconds

> I read PROBLEM.md, board.py, solver.py, and test_solver.py.
>
> The core requirement is **exact distance-to-outcome** (soonest forced win, longest forced loss, otherwise any non-losing move) within **2 seconds** in pure Python, including hidden boards where the win is many moves deep. test_solver.py already has a 9-ply win (`test_wins_with_the_ninth_disc`).
>
> Here are our options, simplest first:
>
> 1. **Plain Negamax (exact score by moves remaining)**
>    - Score wins/losses by remaining discs (e.g. `+(empty_cells + 1)` / `-(empty_cells + 1)`), draws as `0`.
>    - Simplest possible code and trivially guarantees soonest win / longest loss.
>    - Too slow: explores up to $7^d$ nodes, so it will blow past 2s on 9+ ply boards.
>
> 2. **Negamax + Alpha-Beta + Center-First Ordering**
>    - Add alpha-beta pruning and try columns in `(3, 2, 4, 1, 5, 0, 6)` order.
>    - Small code bump, huge speedup over plain negamax.
>    - Still uses `board.py`'s list-of-lists and `just_won` loop, and re-explores transpositions, so deep hidden boards (12+ plies) are still likely to time out.
>
> 3. **Alpha-Beta + Transposition Table (TT) + Forced-Move Shortcuts**
>    - Cache positions with exact / lower-bound / upper-bound scores (relative to remaining cells so distance-to-outcome stays exact).
>    - Check for immediate wins (and ignore non-winning moves when the opponent has an immediate win).
>    - Handles much deeper midgame boards, though Python dict overhead and `board.py` list operations still limit raw node speed.
>
> 4. **Bitboards + Alpha-Beta / Null-Window Search + TT + Threat Ordering**
>    - Keep `board.py` untouched; internally convert the board once into two 49-bit Python integers (`position`, `mask`).
>    - Makes win detection, move make/undo, threat detection, and TT keying (including left-right mirror symmetry) all fast bit ops.
>    - Order moves by winning-threat count and skip moves that hand the opponent a win directly above.
>    - Optionally narrow the score window via null-window search (binary search on the exact score, the standard Pascal Pons solver approach) so pruning is much stronger.
>    - Most code of the realistic options, but very reliable under 2s for deep hidden boards in pure Python.
>
> 5. **Iterative Deepening / Time-Guarded Fallback (addon to #3 or #4)**
>    - Useful if near-empty boards appear in hidden tests: search ply-by-ply for exact wins/losses within the 2s budget and avoid losing moves if a full solve times out.
>
> **Recommendation:** Option **4** (bitboards + TT + threat ordering + null-window search) is the sweet spot for this problem's 2s limit and "many moves away" warning. If you want to start smaller first, Option **3** is a quick stepping stone, though it's more likely to struggle on the hardest hidden boards. Which direction do you want to take?

## 2. Simple

**Prompt**

```text
Build the simplest one, but only look a few discs ahead. Which tests fail, and why?
```

**The agent**, after 11 seconds: edited `solver.py`, ran 4 tests, 1 failed

> I implemented plain negamax with `MAX_DEPTH = 4` in solver.py (wins score `depth`, losses score `-depth`, unresolved/draw positions at the horizon score `0`).
>
> Running `python3 -m unittest -v` (0.020s):
>
> - `test_wins_now` — **pass** (win is 1 disc away, within depth 4)
> - `test_blocks` — **pass** (opponent's threat is 2 discs away, within depth 4)
> - `test_wins_with_the_third_disc` — **pass** (win is 3 discs away, within depth 4)
> - `test_wins_with_the_ninth_disc` — **FAIL** (`0 != 2`)
>
> **Why it fails:**
> In `test_wins_with_the_ninth_disc`, the forced win is 9 discs ahead, past the 4-disc horizon. Within 4 plies, neither player can force a win, so every column scores `0` (tie), and the solver falls back to the first open column (`0`) instead of `2`.

## 3. Further

**Prompt**

```text
How can it see further in 2 seconds? No bitboards and no cache, I have to explain it. Build it.
```

**The agent**, after 32 seconds: edited `solver.py`, ran 4 tests, none failed

> Updated solver.py with no bitboards and no cache. All 4 tests pass in **0.100s**:
>
> ```
> test_blocks ... ok
> test_wins_now ... ok
> test_wins_with_the_ninth_disc ... ok
> test_wins_with_the_third_disc ... ok
> Ran 4 tests in 0.100s — OK
> ```
>
> ### The 4 ideas (easy to explain)
>
> 1. **Alpha-beta pruning:** Stop exploring a column as soon as it can't beat an option you already found. It gives the exact same answer as negamax while skipping huge subtrees.
> 2. **Center-first column order (`3, 2, 4, 1, 5, 0, 6`):** Connect Four lines run through the middle more often, so trying center columns first finds strong moves early and makes alpha-beta prune much harder.
> 3. **Immediate win / forced block shortcuts:**
>    - If you can win on this move, return `empty` (more empty cells left = sooner win).
>    - If the opponent has **two** immediate winning columns, you lose next turn (`-(empty - 1)`)—stop.
>    - If the opponent has **one** immediate winning column, you *must* block it—skip every other column.
> 4. **Iterative deepening with a 1.9s deadline:** Search depth `1, 2, 3, ...` instead of guessing a fixed depth. It stops at the first depth that finds a forced win or forced loss (guaranteeing soonest win / longest holdout), and if time runs out on a huge board, it returns the best move from the last completed depth.
>
> `board.py` is untouched, and `board` is always restored via `undo`.

## 4. Check

**Prompt**

```text
How do we know it's right? Compare it with the slow version, on boards like the ones in the tests.
```

**The agent**, after 20 seconds

> We can verify it with **differential testing**: run the simple, unpruned negamax (no alpha-beta, no center-first ordering, no threat shortcuts) side-by-side against solver.py and check that scores and chosen moves match.
>
> I ran a one-off comparison script (without changing any repo files). Results:
>
> 1. **Test-file boards (`_negamax` exact score agreement, depths 1–5):**
>    - `wins_now`: OK
>    - `blocks`: OK
>    - `wins_3rd`: OK
>    - `wins_9th`: OK
> 2. **50 random midgame boards × depths 1–4 (200 checks):** `0 mismatches`
> 3. **40 random near-endgame boards (33–39 discs played, full exact solve):** `find_best_move` matched the slow solver's optimal score on all 40 (`0 mismatches`), with `board` unchanged after every call.
> 4. **Timings for `find_best_move` on the test boards:**
>    - `wins_now`: col `3` in **0.01 ms**
>    - `blocks`: col `3` in **0.67 ms**
>    - `wins_3rd`: col `4` in **0.38 ms**
>    - `wins_9th`: col `2` in **96.17 ms**
>
> **What this proves—and what it doesn't:**
> - Within the depths the slow solver can reach, our pruning, ordering, and threat shortcuts don't change the exact score or miss the best move.
> - It does **not** guarantee we'll beat the 2s limit on hidden boards deeper than ~9–11 plies; `wins_9th` already takes ~96 ms without a cache or bitboards, and iterative deepening stops at 1.9s if a board is too deep.

## 5. Doubt

**Prompt**

```text
What could still be wrong that this check can't see? Look for it, and fix what you find.
```

**The agent**, after 36 seconds: edited `solver.py`, ran 4 tests, none failed

> I found a real bug that the differential test never triggered because none of those boards timed out:
>
> ### 1. `_Timeout` corrupted `board` (fixed)
> When `time.monotonic() >= deadline` raised `_Timeout` deep in `_negamax`, Python unwound the call stack **skipping every `undo(board, col)`**. On an empty board, that returned with **12 stray discs left on the caller's board**:
> ```
> Empty board: returned col=3 in 1.900s
> Board mutated? True
>   Discs left behind: 12 -> [[], ['Y'], ['Y', 'R'], ['R', 'R', 'Y', 'R', 'R', 'R'], [], ['Y', 'Y'], ['Y']]
> ```
> **Fix:** Wrapped the recursive calls in `try: ... finally: undo(board, col)` in both `_negamax` and `_search_root`.
>
> ### 2. Redundant root threat loop (cleaned up)
> `_search_root` returned `(threats[0], 0)` whenever the opponent had a single immediate threat, which caused `find_best_move` to needlessly re-run `depth = 1..empty`. Immediate wins and opponent threats are now checked once at the top of `find_best_move`.
>
> ### Verification
> - `python3 -m unittest -v`: all 4 tests pass in **0.100s**.
> - Empty-board timeout test: `col=3 in 1.900s, mutated=False`.
>
> ### What's still unfixed by design
> Without bitboards or a cache, boards with a forced win/loss deeper than what alpha-beta can reach in `1.9s` (typically ~10–12+ plies depending on branching) will still hit `_Timeout` and fall back to the last completed depth's move—which only knows no win/loss happens within that shallower depth. If the hidden test suite has deep forced wins, we'll need the transposition table and/or bitboards we ruled out earlier.
