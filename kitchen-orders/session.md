# The session

Recorded with Gemini Helium on 2026-12-31. The prompts and the answers are exactly as they were, mistakes included. If you send the same prompts, you'll get something close to it, not a copy.

## 1. Options ask

**Prompt**

```text
Look at PROBLEM.md and the code. What are our options, simplest first? Show me on a small example. No code yet.
```

**The agent**, after 18 seconds

> This is the **job-shop scheduling problem** minimizing makespan: 3 stations (`prep`=2, `board`=3, `grill`=4), each dish has an ordered tuple of stations (custom recipes allowed, potentially with repeated stations), and we need the exact earliest finish time.
>
> ### Options (simplest first)
>
> 1. **Greedy / list scheduling**
>    - Always start the next ready step on the earliest free station (breaking ties by input order or longest remaining work).
>    - **Pros:** Very simple, instant, stdlib only.
>    - **Cons:** **Not guaranteed optimal.** PROBLEM.md asks for the earliest possible finish, so this is best used as a quick upper bound / starting solution rather than the final solver.
>
> 2. **Exhaustive backtracking (active-schedule DFS)**
>    - Recursively try placing any ready step next, keep the schedule with the smallest finish time.
>    - **Pros:** Exact, small amount of code, stdlib only.
>    - **Cons:** Exponential blowup—won't scale well to a "full table of dishes" without pruning.
>
> 3. **Branch-and-bound (DFS + lower bounds + warm start)**
>    - Same search as (2), but seed `best` with a greedy run and prune any branch whose lower bound is `>= best` (e.g., max of each dish's earliest finish + remaining work, and each station's earliest finish + remaining work).
>    - Add symmetry breaking for duplicate dishes (same `steps`).
>    - **Pros:** Exact, stdlib only, handles small–medium orders and custom recipes cleanly.
>    - **Cons:** Still worst-case exponential on larger, tightly packed tables with varied recipes unless the pruning is strong.
>
> 4. **Constraint solver (CP-SAT, e.g. OR-Tools)**
>    - Model each step as an interval variable, add precedence within each dish, `NoOverlap` per station, and minimize makespan.
>    - **Pros:** Exact, concise, naturally supports custom/repeated stations, and scales comfortably to a full table of dishes.
>    - **Cons:** External dependency.
>
> ---
>
> ### Small example: `[KEBAB, STEAK]`
>
> Using the recipes in kitchen.py:
> - `KEBAB` (dish 0): `prep`(2) → `board`(3) → `grill`(4)
> - `STEAK` (dish 1): `prep`(2) → `grill`(4) → `board`(3)
>
> Both dishes need `prep` first, so the first tie-break decides the finish time:
>
> - **Greedy (input order: `KEBAB` first on `prep`) → finish 12 (or 16):**
>   - `prep`: KEBAB `0–2`, STEAK `2–4`
>   - `board`: KEBAB `2–5`, STEAK `8–11`
>   - `grill`: STEAK `4–8`, KEBAB `8–12` → **12**
>   - *(If `KEBAB` also grabs `grill` at `5–9`, `STEAK` waits for `grill` `9–13` and `board` `13–16` → **16**.)*
>
> - **Exact (backtracking / branch-and-bound / CP-SAT: `STEAK` first on `prep`) → finish 11:**
>   - `prep`: STEAK `0–2`, KEBAB `2–4`
>   - `grill`: STEAK `2–6`, KEBAB `7–11`
>   - `board`: KEBAB `4–7`, STEAK `7–10` → **11**
>
> The difference is just flipping `STEAK` ahead of `KEBAB` on `prep` so `grill` (the 4-min bottleneck) starts at `t=2` instead of `t=4`. Branch-and-bound also immediately discards worse branches once it sees a solution of `11`.
>
> Do you want to stick to stdlib only (branch-and-bound), or are external dependencies like OR-Tools on the table?

## 2. Simple

**Prompt**

```text
Let's start with the simplest one that's always right, even if it's slow, so I can follow it, and run the tests.
```

**The agent**, after 37 seconds: edited `kitchen.py`, ran 4 tests, none failed

> Implemented exhaustive backtracking (semi-active DFS) in kitchen.py.
>
> ### Why it's always right
> - At each step it tries advancing every dish that still has remaining steps.
> - It places that dish's next step as early as both the dish and the station are free: `start = max(dish_free[dish_idx], station_free[station])`.
> - Because any valid schedule can be left-shifted along some topological ordering of its dish and station constraints without getting later, checking all valid step orderings guarantees finding an optimal finish time (including for custom recipes and repeated stations).
>
> ### Tests
> Ran `python3 -m unittest -v`:
> ```text
> test_different_stations_run_together (test_kitchen.KitchenTest) ... ok
> test_empty_order (test_kitchen.KitchenTest) ... ok
> test_single_dish (test_kitchen.KitchenTest) ... ok
> test_two_of_the_same (test_kitchen.KitchenTest) ... ok
>
> ----------------------------------------------------------------------
> Ran 4 tests in 0.000s
>
> OK
> ```
>
> Also verified `[KEBAB, STEAK]` returns finish time `11` (`STEAK` on `prep` first, `0–2`, then `grill` `2–6`, `board` `7–10`; `KEBAB` on `prep` `2–4`, `board` `4–7`, `grill` `7–11`).
>
> When you're ready to speed it up for a full table of dishes, the next clean step is adding lower-bound pruning (branch-and-bound) and symmetry breaking on top of this same search.

## 3. Speedup

**Prompt**

```text
How does that hold up on a full table? Speed it up with one simple idea I can explain, and test it.
```

**The agent**, after 21 seconds: edited `kitchen.py`, ran 4 tests, none failed

> ### How the plain backtracking held up
>
> Before pruning:
> - `2 dishes` (`[KEBAB, STEAK]`): finish `11`, `0.0001s`
> - `3 dishes` (`[KEBAB, STEAK, KEBAB]`): finish `15`, `0.0055s`
> - `4 dishes` (`[KEBAB, STEAK, KEBAB, STEAK]`): finish `18`, `1.2393s`
> - `5 dishes` would hit **168M+** leaves (minutes), so plain DFS doesn't survive a full table.
>
> ### The one simple idea: lower-bound pruning (branch-and-bound)
>
> Updated kitchen.py to stop exploring a branch whenever even an optimistic finish time can't beat the best complete plan we already found:
>
> - For each dish: `dish_free[i] + dish_remaining[i]` (even if it never waits on a station again).
> - For each station: `station_free[s] + station_remaining[s]` (even if it has zero idle gaps from now on).
> - Take the max of those. If `lower_bound() >= best_end`, return immediately.
>
> Since neither bound can overestimate any valid completion of the current branch, it never prunes an optimal schedule.
>
> ### Tests & benchmark
>
> All 4 unit tests in test_kitchen.py pass (`0.000s`):
> ```text
> test_different_stations_run_together (test_kitchen.KitchenTest) ... ok
> test_empty_order (test_kitchen.KitchenTest) ... ok
> test_single_dish (test_kitchen.KitchenTest) ... ok
> test_two_of_the_same (test_kitchen.KitchenTest) ... ok
>
> Ran 4 tests in 0.000s
> OK
> ```
>
> With lower-bound pruning:
> | Order | Finish | Before | After |
> | --- | ---: | ---: | ---: |
> | 2 dishes | 11 | `0.0001s` | `0.0001s` |
> | 3 dishes | 15 | `0.0055s` | `0.0009s` |
> | 4 dishes | 18 | `1.2393s` | `0.0030s` (~413× faster) |
> | 5 dishes | 22 | impractical | `0.1036s` |
>
> It's a huge win, though very large tables (e.g., 6+ dishes with varied recipes) will still grow quickly unless we add another step like symmetry breaking for identical dishes, a greedy warm start, or a stronger bound / solver.

## 4. Check

**Prompt**

```text
How do we know it's still right? Can you check all the rules and compare with the slow one on small random orders?
```

**The agent**, after 16 seconds

> Checked the pruned `schedule()` in kitchen.py against the unpruned DFS oracle on **206 orders** (6 edge cases + 200 seeded random orders with 1–3 dishes, 1–4 steps per dish, including repeated stations).
>
> ### Rules verified on every returned plan
> - Empty order returns `[]`.
> - Every `Block` has a valid dish index, a station in `MINUTES`, `start >= 0`, and `end - start == MINUTES[station]`.
> - Each dish's blocks, sorted by start time, match `dish.steps` exactly with no overlap (`a.end <= b.start`).
> - Each station's blocks have no overlap (`a.end <= b.start`).
> - Finish time matches the slow unpruned oracle (`finish(got) == finish(expected)`).
>
> ### Edge cases included
> - `[]`
> - `[Dish("empty", ())]`
> - `[Dish("repeat", ("grill", "grill", "prep", "grill"))]`
> - `[KEBAB, STEAK]` and `[KEBAB, KEBAB, STEAK]`
> - Custom overlapping recipes (`board`→`prep`, `board`→`board`, `prep`)
>
> ### Result
> ```text
> PASS: 206 orders (6 edge cases + 200 random orders) matched oracle and passed all rules.
> ```
>
> In short, it's guaranteed to stay right because both bounds (`dish_free[i] + dish_remaining[i]` and `station_free[s] + station_remaining[s]`) can never be greater than the finish time of any valid completion of that branch—so pruning when `lower_bound() >= best_end` only drops branches that cannot beat the best plan already found.
>
> I didn't modify test_kitchen.py; let me know if you'd like these rule and oracle checks added there.

## 5. Stress

**Prompt**

```text
What could still go wrong on weird recipes or bigger orders? Try some and fix what you find, keeping it simple.
```

**The agent**, after 27 seconds: edited `kitchen.py`, ran 4 tests, none failed

> ### What broke on bigger orders
> All weird recipes (empty dishes, repeated stations, disjoint stations) were already correct, but bigger orders exposed two weak spots:
> 1. **`6x KEBAB` timed out (>2s):** our station lower bound assumed `grill` could start at `t = 0`, missing that every kebab has to spend `prep`(2) + `board`(3) = `5` minutes before it can reach `grill`. So the bound was `24` instead of `29`, and barely pruned.
> 2. **`3x KEBAB + 3x STEAK` took `1.0106s`:** duplicate dishes in the same state were being explored in every possible order.
>
> ### Two simple fixes in kitchen.py
> 1. **Track earliest arrival per station** in `lower_bound()`:
>    - For each station with remaining work, use `max(station_free[s], earliest_on[s]) + station_remaining[s]`, where `earliest_on[s]` is the earliest time any dish can actually reach its next step on `s`.
>    - Still never overestimates any valid completion.
> 2. **Skip duplicate ready dish states** at the same search node:
>    - Use `(dish.steps[step_idx:], dish_free[dish_idx])` in a `seen_states` set so identical dishes that are free at the same time aren't tried redundantly.
>
> ### Before vs. after
> | Order | Finish | Before | After |
> | --- | ---: | ---: | ---: |
> | `6x KEBAB` | 29 | TIMEOUT (`>2s`) | `0.0001s` |
> | `3x KEBAB + 3x STEAK` | 26 | `1.0106s` | `0.0157s` (~64× faster) |
> | `8x grill-only` | 32 | `0.0001s` | `0.0000s` |
> | `4x prep + 4x grill` | 16 | `0.0001s` | `0.0000s` |
> | `long repeated + 3 short` | 24 | `0.0002s` | `0.0003s` |
> | `all empty dishes` | 0 | `0.0000s` | `0.0000s` |
> | `1 empty + 2 KEBAB` | 13 | `0.0001s` | `0.0000s` |
>
> ### Verification
> - `python3 -m unittest -v`: all 4 tests pass (`0.000s`).
> - Oracle + full rule check: `205` orders (5 edge cases + 200 seeded random orders with 1–3 dishes, 1–4 steps, repeated stations) all passed every rule and matched the unpruned DFS finish time.
>
> *What's still left if orders get much larger:* a table of ~8–10 dishes with all-different custom recipes (no duplicate states to skip) can still grow exponentially. At that point, adding a fast greedy warm start or moving to a constraint solver (like OR-Tools CP-SAT) is the next step.
