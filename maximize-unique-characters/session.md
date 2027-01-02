# The session

Recorded with Gemini Helium on 2027-01-01. The prompts and the answers are exactly as they were, mistakes included. If you send the same prompts, you'll get something close to it, not a copy.

## 1. Ask

**Prompt**

```text
Read PROBLEM.md and the code. Can we just pick the longest words first? If not, what works that's simple to explain? Show me on a small example. No code yet.
```

**The agent**, after 15 seconds

> No — picking the longest words first fails, even if you rank by **unique** character count instead of raw length.
>
> ### Why greedy fails (using `EXAMPLE_WORDS` from words.py)
>
> In words.py, the alphabet is `"abdfilmrsuwz"` (12 chars) and the words are:
>
> | Word | Unique chars | Count |
> |---|---|---:|
> | `wizard` | `a, d, i, r, w, z` | 6 |
> | `film` | `f, i, l, m` | 4 |
> | `draw` | `a, d, r, w` | 4 |
> | `law` | `a, l, w` | 3 |
> | `mud` | `d, m, u` | 3 |
> | `bus` | `b, u, s` | 3 |
> | `dim` | `d, i, m` | 3 |
>
> - **Greedy (longest first):** picks `wizard` (6 chars). That blocks `law`, `mud`, `film`, `draw`, and `dim` because each shares a letter with `wizard`. Only `bus` (3 chars) still fits.
>   - Result: `["wizard", "bus"]` → **9 unique chars**.
> - **Optimal:** skip `wizard`, and pick `film` (4) + `draw` (4) + `bus` (3).
>   - Result: `["film", "draw", "bus"]` → **11 unique chars** (only `z` is missing).
>
> *(As a separate pitfall, raw string length also overcounts repeated letters inside a word like `"noon"`, which PROBLEM.md says count only once.)*
>
> ### A simple approach that works: Backtracking with pruning
>
> 1. **Filter & deduplicate by character set:** Ignore empty words and words with any character outside `alphabet`. For each remaining word, represent it by its set of unique characters (a bitmask works well in Python because Python integers handle arbitrarily large alphabets). If two words have the exact same character set, keep only one of them.
> 2. **Sort by unique character count (largest first):** This finds a good answer early so pruning can skip weak branches quickly.
> 3. **Explore take-or-skip:** At each word, try:
>    - **Take it** (if it shares no characters with the words already picked), then recurse.
>    - **Skip it**, then recurse.
> 4. **Prune impossible branches (upper bound):** Before going deeper, count how many *unused* characters even appear in the remaining words. If `current_count + remaining_unused_count <= best_count`, stop this branch—it cannot beat the best solution found so far.
>
> ### Walkthrough on `EXAMPLE_WORDS`
>
> Sorted by unique character count: `wizard`(6), `film`(4), `draw`(4), `law`(3), `mud`(3), `bus`(3), `dim`(3).
>
> 1. **Take `wizard` (6):** only `bus` (3) is disjoint → best is now `["wizard", "bus"]` (**9**).
> 2. **Skip `wizard`:**
>    - Remaining words are `film, draw, law, mud, bus, dim`, which cover 11 unused chars (`a,b,d,f,i,l,m,r,s,u,w`). Since `0 + 11 > 9`, keep going.
>    - **Take `film` (4):**
>      - `draw` (4) is disjoint → take it (**8**).
>      - `law`, `mud`, `dim` conflict; `bus` (3) is disjoint → take it (**11**).
>      - New best: `["film", "draw", "bus"]` (**11**).
>    - **All remaining branches** (like skipping `film` or skipping `draw`) have fewer than 11 unused chars left (or can't reach >11), so they get pruned immediately and we return `["film", "draw", "bus"]`.
>
> This is guaranteed to find the exact maximum and stays fast on dozens or hundreds of words (especially with mask deduplication and the unused-char upper bound). Ready to implement it in words.py whenever you want.

## 2. Build

**Prompt**

```text
Makes sense. Build that, as simple as you can, and run the tests.
```

**The agent**, after 19 seconds: edited `words.py`, ran 6 tests, 5 failed, edited `words.py`, ran 6 tests, none failed

> Implemented `max_unique` in words.py using bitmask deduplication, sorting by unique character count descending, and take-or-skip backtracking with a suffix-OR upper bound.
>
> One minor compatibility note: the local Python version doesn't support `int.bit_count()`, so the implementation uses `bin(...).count("1")` instead and caches each word's unique-character count before searching.
>
> ### Verification
> - `python3 -m unittest -v test_words.py` — **6/6 tests passed** in 0.000s.
> - `EXAMPLE_WORDS` with `EXAMPLE_ALPHA` returned `['film', 'draw', 'bus']` (11 unique characters).

## 3. Check

**Prompt**

```text
How do we know it's right? Compare it with a slow version that tries every subset, on small random lists.
```

**The agent**, after 11 seconds

> Ran a one-off differential check comparing `max_unique` in words.py against a brute-force solver that tries every subset with `itertools.combinations`, validating every output with `check_valid` from test_words.py.
>
> ### Result
> `OK: 511 cases matched brute force (11 edge cases + 500 random cases).`
>
> ### What was checked
> - **11 edge cases:** empty word lists, empty alphabets, empty-string words, words entirely outside the alphabet, repeated letters & anagrams, duplicate characters in the alphabet, duplicate words, non-ASCII (Greek) alphabets, `EXAMPLE_WORDS`, and `MONTHS`.
> - **500 random cases (seed `42`):** alphabets of size 1–10 (letters, digits, symbols, sometimes with duplicate chars), 0–12 words of length 1–5, including occasional empty words, duplicate words, and out-of-alphabet characters.
>
> Every case returned a valid subset whose unique-character count matched the brute-force maximum.

## 4. Doubt

**Prompt**

```text
What could still break or get slow on weird inputs or big lists? Try a few and fix what you find, keeping it simple.
```

**The agent**, after 45 seconds: edited `words.py`, ran 6 tests, none failed

> I stress-tested the previous implementation on larger and weirder inputs and found two real issues:
>
> ### What broke / got slow
> 1. **Recursion limit crash (`RecursionError`)** on `1200` distinct single-character words (1,200 recursive calls exceeds Python's default recursion limit of 1,000).
> 2. **Timeout (>2.0s)** on `200` random 3-letter words over `a-z`:
>    - The old `suffix_or` bound included *conflicting* words that could never be picked together, so it stayed at `26` until the very end of the list.
>    - Because every word had size 3, the true maximum was `24` (`8 × 3`), so the search kept exploring forever looking for an impossible `25` or `26`.
>
> ### Simple fixes made in words.py
> - **Iterative stack instead of recursion** — removes the recursion-depth crash.
> - **Keep only still-compatible candidates** when taking a word, and compute the upper bound from their union (much tighter than `suffix_or`).
> - **Round the upper bound down to `step = gcd` of word unique-char counts**, and **stop immediately** as soon as `best_score == max_possible`.
>
> ### Before vs after
>
> | Input | Before | After |
> |---|---|---|
> | 1200 single-char words | `RecursionError` | `0.049s` (1200 chars) |
> | 200 random 3-letter (`a-z`) | Timeout (`>2.0s`) | `0.000s` (24 chars) |
> | 200 random 3-or-4-letter (`a-z`) | — | `0.001s` (26 chars) |
> | 100 random 4-letter (`a-z`) | `0.155s` | `0.000s` (24 chars) |
> | 60 random 3-letter (`a-z`) | `0.061s` | `0.000s` (24 chars) |
>
> ### Verification
> - `python3 -m unittest -v test_words.py` — **6/6 passed** in `0.000s`.
> - Brute-force differential check on **500 random small lists** — **500/500 passed**.
> - One known remaining trade-off: mixed-size dense lists (e.g., 200 3-letter words plus a single 2-letter word, where `gcd` drops to `1`) still search more heavily (~0.45s in my test). Keeping it simple for now rather than adding heavier branch-and-bound machinery.
