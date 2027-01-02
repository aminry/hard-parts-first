# The session

Recorded with Gemini Helium on 2027-01-01. The prompts and the answers are exactly as they were, mistakes included. If you send the same prompts, you'll get something close to it, not a copy.

## 1. Ask

**Prompt**

```text
Read PROBLEM.md and the code. Would hunt and target be enough here, or what are our simple options? Show me on a small example. No code yet.
```

**The agent**, after 25 seconds

> ### Would Hunt and Target be enough?
>
> **Plain** Hunt and Target (scanning every cell): **no, likely not.**
> - In test_solver.py, the 10×10 test has two 3-cell ships and requires an average **under 50 shots**. Scanning all 100 cells takes too many hunt shots on average.
>
> **Hunt and Target + parity**: **yes, easily.**
> - Since every ship of length `k` must cover at least one cell where `(row + col) % k == 0`, you only need to hunt on cells matching `(r + c) % min_len == 0` (where `min_len = min(board.ship_sizes)`).
> - On a 10×10 board with `(3, 3)`, that cuts the hunt pool from **100 cells down to 33–34**, so you'll typically finish well under 50 shots.
>
> ### Two subtle gotchas from the code
>
> 1. **Ships may touch side by side** (PROBLEM.md, board.py).
>    - `"SUNK"` doesn't tell you *which* cells belonged to the sunk ship.
>    - If you clear your target queue on `"SUNK"` or mark neighbors of sunk cells as water, you can miss an adjacent ship you already grazed. Keeping queued neighbors from earlier `"HIT"`s avoids that.
> 2. **`"SUNK"` doesn't tell you which ship length was sunk.**
>    - PROBLEM.md notes hidden tests use other boards and fleets.
>    - With mixed ship sizes (e.g. `(2, 3, 4)`), you can't safely raise your parity step when you see `"SUNK"`. Using the fixed `min(board.ship_sizes)` is always safe (and degrades cleanly to step `1` if there's a 1-cell ship).
>    - You *do* know the total ship count (`len(board.ship_sizes)`), so decrementing it on each `"SUNK"` tells you when to stop.
>    - Track fired cells so you never re-shoot one (re-shooting returns `"MISS"` and still increments `board.shots`, board.py).
>
> ### Simple options
>
> | Option | Idea | Tradeoff |
> |---|---|---|
> | **1. Plain Hunt & Target** | Scan/random hunt + explore 4 neighbors of hits | Simplest, but hunts all 100 cells on 10×10 — risks failing `< 50` |
> | **2. Parity Hunt & Target** | Only hunt `(r + c) % min(ship_sizes) == 0` + target queue (kept across `"SUNK"`) | Minimal extra code, always safe for touching/mixed fleets, easily beats `< 50` on `(3, 3)` |
> | **3. Placement-count heatmap** | Score each unshot cell by how many valid H/V placements fit the fleet | Best efficiency (especially on mixed fleets like `(2, 5)`), more logic to get right with touching ships |
>
> Option 2 is the sweet spot to start with.
>
> ### Small example (4×4, two touching 3-cell ships)
>
> Suppose the fleet is `(3, 3)`:
> - **Ship A:** `(0, 1), (1, 1), (2, 1)`
> - **Ship B:** `(0, 2), (1, 2), (2, 2)` (touching Ship A side by side)
>
> Parity-3 hunt cells `P` (`(r + c) % 3 == 0`) — only **6 of 16** cells:
>
> ```text
>     0   1   2   3
> 0 [ P   .   .   P ]
> 1 [ .   .   P   . ]
> 2 [ .   P   .   . ]
> 3 [ P   .   .   P ]
> ```
>
> Both ships are guaranteed to cross a `P` cell: Ship A covers `(2, 1)` and Ship B covers `(1, 2)`.
>
> Walkthrough of Parity Hunt & Target:
> 1. Hunt `(0, 0)` → `MISS`
> 2. Hunt `(0, 3)` → `MISS`
> 3. Hunt `(1, 2)` → **`HIT`** (Ship B). Queue its unshot orthogonal neighbors: `(0, 2), (2, 2), (1, 1), (1, 3)`.
> 4. Target `(0, 2)` → **`HIT`** (Ship B). Queue its unshot neighbors: `(0, 1)`.
> 5. Target `(2, 2)` → **`SUNK`** (Ship B is down; `ships_left` becomes `1`).
>    - **Why keeping the queue matters:** we do *not* wipe the remaining targets `(1, 1), (1, 3), (0, 1)`.
> 6. Target `(1, 1)` → **`HIT`** (Ship A, touching Ship B). Queue its unshot neighbors: `(2, 1), (1, 0)`.
> 7. Target `(1, 3)` → `MISS`.
> 8. Target `(0, 1)` → **`HIT`** (Ship A).
> 9. Target `(2, 1)` → **`SUNK`** (Ship A is down; `ships_left` becomes `0`, done in 9 shots).
>
> If you want, I can implement Option 2 (Parity Hunt & Target) in solver.py next and run test_solver.py.

## 2. Build

**Prompt**

```text
Makes sense. Build the strongest option if it's still easy to explain, and run the tests.
```

**The agent**, after 31 seconds: edited `solver.py`, ran 2 tests, none failed

> Implemented the placement-count heatmap (Option 3) in solver.py.
>
> ### How it works
> 1. Track every cell's state: `"UNKNOWN"`, `"MISS"`, `"HIT"`, or `"SUNK"`.
> 2. In `_score_cells`, slide every horizontal and vertical window of each length in `board.ship_sizes` across the grid, skipping any window that contains `"MISS"` or `"SUNK"`.
>    - **Hunt mode** (`active_hits` empty): add `+1` to each `"UNKNOWN"` cell in every valid window.
>    - **Target mode** (`active_hits` non-empty): only count windows touching at least one cell in `active_hits`, weighted by how many `active_hits` they overlap so extending a line beats checking perpendicular cells.
> 3. Fire at the highest-scoring `"UNKNOWN"` cell (never repeating a shot).
> 4. On `"HIT"`, add it to `active_hits`. On `"SUNK"`, decrement `ships_left` and clear `active_hits` — while leaving previously hit cells marked `"HIT"` in the grid so they remain passable if a touching ship still needs to be found.
>
> ### Results
> - `python3 -m unittest -v`: **2/2 passed** (`0.039s`)
>   - `test_correctness_6x6`: ok
>   - `test_efficiency_10x10`: ok — **26.70 shots avg** (target `< 50`)
> - Extra checks:
>   - 200× `10x10` `(3, 3)`: **26.32 shots avg**
>   - 100× `10x10` `(5, 4, 3, 3, 2)`: **47.38 shots avg**
>   - Touching ships (`4x4` side-by-side, `5x5` stacked `3x3`), 1-cell ships with mixed sizes, and empty fleet: all passed
>
> No changes were made to board.py or test_solver.py.

## 3. Stress

**Prompt**

```text
How well does that hold up on hundreds of random boards, touching ships, and other fleets? Compare it with hunt and target.
```

**The agent**, after 26 seconds

> Ran **3,400 boards** across 8 suites comparing solver.py (Heatmap) against Parity Hunt & Target (keeping target queue across `"SUNK"`) and Plain Hunt & Target.
>
> **Zero failures (`fail=0`) for all three solvers on every suite.**
>
> | Suite | Heatmap (`solver.py`) | Parity Hunt & Target | Plain Hunt & Target |
> |---|---:|---:|---:|
> | `500× 10×10 (3, 3)` | **27.12** (p95 39, max 45) | 32.16 (p95 43, max 44) | 63.19 (p95 96, max 100) |
> | `500× 10×10 (5,4,3,3,2)` | **48.14** (p95 65, max 75) | 60.90 (p95 70, max 73) | 82.24 (p95 99, max 100) |
> | `500× 10×10 (2, 5)` | **32.92** (p95 55, max 65) | 41.96 (p95 58, max 59) | 64.49 (p95 98, max 100) |
> | `500× 10×10 (5, 5, 5)` | **29.69** (p95 35, max 40) | 43.00 (p95 51, max 54) | 72.73 (p95 98, max 100) |
> | `500× 6×6 (3, 3)` | **13.88** (p95 18, max 20) | 17.08 (p95 22, max 23) | 24.05 (p95 35, max 36) |
> | `300× 8×8 (4,3,2,1)` | **40.59** (p95 62, max 64) | 50.42 (p95 63, max 64) | 50.42 (p95 63, max 64) |
> | `300× 10×10 touching (3,3)` | 29.10 (p95 40, max 43) | **26.18** (p95 40, max 43) | 52.42 (p95 95, max 100) |
> | `300× 10×10 touching (4,3,3)` | **31.81** (p95 47, max 50) | 33.53 (p95 46, max 48) | 59.18 (p95 98, max 100) |
>
> ### Key takeaways
> - **Plain Hunt & Target** averages **63.19** on `10×10 (3, 3)` — clearly fails the `< 50` bar.
> - **Heatmap wins 7 of 8 suites**, with its biggest advantage on:
>   - Mixed/large fleets (`48.14` vs `60.90` on classic `(5,4,3,3,2)`, `29.69` vs `43.00` on `(5,5,5)`).
>   - Fleets with a 1-cell ship (`40.59` vs `50.42`), where parity collapses to step `1` (identical to plain Hunt & Target).
> - **One place Parity Hunt & Target edges ahead:** on forced touching `(3, 3)` (`26.18` vs `29.10`), because keeping the target queue across `"SUNK"` immediately finishes a grazed neighbor, whereas Heatmap clears `active_hits` on `"SUNK"` and briefly goes back to hunting (still finishing with `0` failures and max `43`).
> - **Slightly lower worst-case ceiling on parity:** Parity Hunt & Target's `max` is a few shots tighter on `(3, 3)` and `(5, 4, 3, 3, 2)` because it guarantees covering every parity cell without ever wasting a shot near a sunk ship's leftovers.
> - **Runtime:** Parity Hunt & Target is ~50–170× faster (`0.01–0.02s` per 500 games vs `0.86–3.13s` for Heatmap), though Heatmap is still only ~2–6 ms per game.
>
> No files were modified; solver.py stays as implemented.

## 4. Audit

**Prompt**

```text
What still breaks or wastes shots, even on edge cases? Check it, and fix what's worth fixing.
```

**The agent**, after 70 seconds: edited `solver.py`, ran 2 tests, none failed

> Running the comparison across the variants; I'll report the results once it finishes.
> Found two real issues and fixed both in solver.py, plus one small cleanup:
>
> ### What broke or wasted shots
> 1. **Crash on a 0-length ship in `board.ship_sizes`:** an empty ship can never return `"SUNK"`, so the loop ran until `cell` became `None` and raised `TypeError`.
>    - **Fix:** filter out lengths `<= 0` when initializing `ship_sizes` and return early if empty.
> 2. **Wasted shots on touching ships (clearing all `active_hits` on `"SUNK"`):** when sinking Ship A, `active_hits` belonging to an unrelated, still-alive Ship B were wiped out, sending the solver back to hunt mode unnecessarily.
>    - **Fix:** on `"SUNK"` at `(r, c)`, only remove `active_hits` lying on a contiguous horizontal or vertical line through `(r, c)` within `max_len`. Any other `active_hit` cannot belong to the sunk ship and stays targeted.
> 3. **Minor cleanup:** skipped the duplicate second direction for length-1 windows.
>
> ### What I tested and deliberately skipped
> Down-weighting old `"HIT"` cells in hunt mode (`0.25` and `0.0`) hurt touching ships badly (e.g., max shots jumped to `93` on touching `(4,3,3)` and `96` on `(5,4,3,3,2)` at `w=0.0`), so I kept old `"HIT"` cells at full weight `1.0`.
>
> ### Benchmark improvement (before → after)
> | Suite | Before | After (`keep_unrelated`) | Delta |
> |---|---:|---:|---:|
> | `500× 10×10 (3,3)` | 27.12 (max 45) | **26.63** (max 45) | −0.49 |
> | `500× 10×10 (5,4,3,3,2)` | 48.14 (max 75) | **47.27** (max 73) | −0.87 |
> | `300× 10×10 touch (3,3)` | 29.10 (max 43) | **25.95** (max 43) | **−3.15** |
> | `300× 10×10 touch (4,3,3)` | 31.81 (max 50) | **28.97** (max 50) | **−2.84** |
> | `300× 8×8 (4,3,2,1)` | 40.59 (max 64) | **40.50** (max 64) | −0.09 |
>
> On touching `(3, 3)`, the heatmap now edges out Parity Hunt & Target (`25.95` vs `26.18`) as well.
>
> ### Verification
> - `python3 -m unittest -v`: **2/2 passed** (`0.036s`) — `test_solver` 20-board average is now **26.35 shots** (down from `26.70`).
> - Edge cases (`1×1`, full `2×2`/`3×3`, touching `4×4`, empty fleet, empty ship in fleet, length-10 ship, all 1-cell ships): **8/8 passed**.
