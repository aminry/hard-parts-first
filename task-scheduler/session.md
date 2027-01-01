# The session

Recorded with Gemini Helium on 2026-12-31. The prompts and the answers are exactly as they were, mistakes included. If you send the same prompts, you'll get something close to it, not a copy.

## 1. Ask

**Prompt**

```text
Look at PROBLEM.md and the starter files. Is this topological sort for both functions? Show me a small example first, no code yet.
```

**The agent**, after 13 seconds

> **No — only for `job_order`.**
>
> - **`job_order(jobs)`** in planner.py is purely topological sort (plus raising `ValueError` on cycles).
> - **`plan(jobs, people)`** requires topological order to be valid, **but** any arbitrary topological order won't necessarily finish as early as possible. Choosing *which* ready job to run next is a scheduling problem ($P \mid \text{prec} \mid C_{\max}$), which is NP-hard in general.
>
> ### Small example (2 people)
>
> Jobs:
> - `a`: 1 hr (no dependencies)
> - `b`: 3 hrs (no dependencies)
> - `c`: 3 hrs (no dependencies)
> - `d`: 1 hr (waits for `a`)
>
> Both orders below are valid topological sorts (in both, `a` is before `d`), yet they produce different finish times:
>
> 1. **Order: `b, c, a, d` → finishes at hour 5**
>    - Person 0: `b` (0–3), then `a` (3–4), then `d` (4–5)
>    - Person 1: `c` (0–3), then idle (3–5)
>
> 2. **Order: `a, b, c, d` → finishes at hour 4 (optimal)**
>    - Person 0: `a` (0–1), then `c` (1–4)
>    - Person 1: `b` (0–3), then `d` (3–4)
>
> Even though `b` and `c` are longer, delaying `a` leaves `d` stuck behind it at the end. In fact, test_planner.py checks `ROOM` with 2 people finishing in **13** hours (total work is 25 hours, so the ceiling is $\lceil 25/2 \rceil = 13$).
>
> One thing to keep in mind from PROBLEM.md: projects can have hundreds of jobs and will be tested on unseen cases. A simple greedy heuristic (like longest-remaining-path / critical-path priority) is fast and handles many cases well, though on tricky inputs you may need to think about whether it always hits the exact optimum or if a stronger search/solver is warranted.
>
> Let me know how you'd like to approach `plan` before we write any code.

## 2. Simple

**Prompt**

```text
Makes sense. Build a simple version first, it doesn't have to be perfect yet, and run the tests.
```

**The agent**, after 16 seconds: edited `planner.py`, ran 5 tests, none failed

> Implemented the simple first version in planner.py:
>
> - **`job_order(jobs)`**: Kahn's topological sort; raises `ValueError` if a cycle prevents ordering all jobs.
> - **`plan(jobs, people)`**: Event-driven list scheduler using longest remaining path (`tail`) as priority for ready jobs, assigning them to free people as earlier jobs finish.
>
> All 5 tests pass (`python3 -m unittest -v`):
>
> ```text
> test_cycle (test_planner.PlannerTest) ... ok
> test_one_person_does_everything (test_planner.PlannerTest) ... ok
> test_order (test_planner.PlannerTest) ... ok
> test_room_finishes_in_13 (test_planner.PlannerTest) ... ok
> test_two_people_share (test_planner.PlannerTest) ... ok
>
> Ran 5 tests in 0.000s
>
> OK
> ```
>
> Keep in mind that greedy critical-path scheduling is fast and handles test_planner.py, though it isn't guaranteed to find the minimum possible finish time on every unseen graph. Let me know if you want to stress-test it against tricky cases or improve the scheduler.

## 3. Check

**Prompt**

```text
These tests barely check the plan. Can you check all the rules, and compare with the best possible plan on small random projects?
```

**The agent**, after 16 seconds

> Checked all rules from PROBLEM.md and ran `plan()` against an exact branch-and-bound solver on 250 random small projects (4–8 jobs, 2–3 people, durations 1–5 hrs, random DAG edges):
>
> ### Results
> - **Rule compliance:** **250 / 250 valid** — exact job count, unique jobs, valid person IDs (`0` to `people - 1`), integer times with `start >= 0` and `end == start + hours`, no overlapping shifts per person, and all dependencies finish before dependents start. Also confirmed `plan([], 2)` returns `[]` and cycles raise `ValueError`.
> - **Optimality vs. exact best possible:** **10 / 250 (4.0%) suboptimal** (each missed by 1 hour).
>
> ### Smallest counterexample found (`people = 2`, Trial 142)
> - `j0`: 1 hr (no deps) — tail = 3
> - `j1`: 4 hrs (no deps) — tail = 4
> - `j2`: 3 hrs (no deps) — tail = 3
> - `j3`: 2 hrs (waits for `j0`) — tail = 2
>
> - **Current `plan()` finishes at hour 6:**
>   - At `t=0`: `j1` (0–4) and `j0` (0–1) start.
>   - At `t=1`: `j2` (tail 3) beats `j3` (tail 2), so `j2` (1–4) starts.
>   - At `t=4`: `j3` (4–6) runs alone while the other person is idle.
> - **Optimal finishes at hour 5:**
>   - Person 0: `j0` (0–1), then `j1` (1–5)
>   - Person 1: `j2` (0–3), then `j3` (3–5)
>
> A few other suboptimal cases from the same run (all `people = 2`):
> - Trial 28 (6 jobs): got **10**, optimal **9**
> - Trial 76 (8 jobs): got **14**, optimal **13**
> - Trial 77 (8 jobs): got **14**, optimal **13**
> - Trial 126 (7 jobs): got **12**, optimal **11**
>
> Since the greedy rule only looks at the longest remaining path, it can leave a short tail job stranded at the end (like `j3` in Trial 142). Would you like me to add a proper rule-checking test suite to test_planner.py and upgrade `plan()` to do better (e.g., better tie-breaking/heuristics + bounded search or multi-start list scheduling for larger graphs)?

## 4. Doubt

**Prompt**

```text
Let's keep it simple, I have to explain it. What weird or big inputs could break it? Try some and fix what you find.
```

**The agent**, after 25 seconds: edited `planner.py`, ran 11 tests, none failed

> Tested the edge cases and large inputs against planner.py:
>
> ### What I tried
> - Empty job list (`[]`)
> - Single job with more people than jobs
> - Self-cycles and partial cycles (for both `job_order` and `plan`)
> - Duplicate entries in `waits_for`
> - Invalid `people` (`0`, `-1`)
> - Huge job durations (`10**12` hours)
> - Deep chain (2,000 jobs)
> - Dense DAG (300 jobs, ~45,000 edges)
> - Wide DAG (500 independent jobs, 10 people)
> - Huge `people` count (`10_000_000` people for 5 jobs)
>
> ### What broke / was wasteful, and what I fixed
> 1. **Huge `people` count blew up memory and time:** `free_people = list(range(people))` allocated 10 million integers (0.22s for just 5 jobs; would OOM on `10**9`). Fixed to `list(range(min(people, len(jobs))))` since you can never use more people than jobs.
> 2. **Duplicate graph build inside `plan()`:** `plan()` built the graph and then called `job_order()`, which built it a second time. Extracted a tiny `_topo_order(dependents, indegree)` helper so `plan()` builds the graph once.
>
> Everything else already held up cleanly:
> - Event-driven simulation jumps directly between finish times, so huge durations (`10**12`) are instant.
> - Kahn's algorithm and the reversed-order `tail` loop are iterative, so deep chains don't hit Python's recursion limit.
> - Duplicate `waits_for` entries stay consistent because `indegree` counts each edge once per occurrence in `waits_for`.
>
> Added the rule checker and these edge/scale tests to test_planner.py. All 11 tests pass in 0.021s (`python3 -m unittest -v`).
>
> The algorithm itself is still just:
> 1. Topological sort (Kahn's algorithm) to check for cycles and order jobs.
> 2. Walk backward to compute each job's longest remaining path (`tail`).
> 3. Whenever a person is free, give them the ready job with the largest `tail`.
