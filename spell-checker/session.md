# The session

Recorded with Gemini Helium on 2027-01-01. The prompts and the answers are exactly as they were, mistakes included. If you send the same prompts, you'll get something close to it, not a copy.

## 1. Ask

**Prompt**

```text
Read PROBLEM.md and the code. Instead of scanning, can we try every edit of the query? If not, what would work that I can explain? Show me a small example, no code yet.
```

**The agent**, after 17 seconds

> I read PROBLEM.md, checker.py, and test_checker.py.
>
> ### Can we try every edit of the query?
>
> Not reliably, for two reasons:
>
> 1. **Combinatorial blowup at distance 2+:** For a word of length $L$ and alphabet size $\Sigma$, distance 1 produces roughly $52L + 26$ strings (manageable). Distance 2 generates edits *of* edits, which grows roughly like $(L \cdot \Sigma)^2$—for a 10-letter word with 26 letters, that's hundreds of thousands of candidates on a single keystroke, and far worse for longer words.
> 2. **Unbounded alphabet and distance:** PROBLEM.md does not restrict queries or dictionary words to lowercase `a–z`, and `max_distance` is a parameter rather than fixed at 2. If you don't know the alphabet (or it's large Unicode), generating every possible insertion and substitution isn't practical.
>
> ---
>
> ### What works well and is easy to explain: Symmetric Delete (SymSpell)
>
> Instead of generating insertions, deletions, and substitutions on the query, **only generate deletions**—once for each dictionary word when building the index, and once for the query during lookup.
>
> **Why it works:** If two strings are within $d$ edits, you can always turn them into the *same* string using at most $d$ deletions from each side:
> - **Deletion** from the word → 1 delete on the word, 0 on the query.
> - **Insertion** into the word → 0 deletes on the word, 1 on the query.
> - **Substitution** → 1 delete on the word, 1 on the query (they meet in the middle).
>
> Crucially, deletions don't depend on the alphabet size at all. For a 10-letter word with $d = 2$, there are only $1 + 10 + \binom{10}{2} = 56$ delete keys instead of hundreds of thousands of full edits.
>
> At query time:
> 1. Generate all strings formed by deleting $0 \dots d$ characters from `query`.
> 2. Look up each deleted string in the prebuilt index to gather candidate dictionary words.
> 3. For each unique candidate, compute the **exact** Levenshtein distance to `query` (this drops false positives where two words happen to share a delete key but are actually more than $d$ edits apart).
> 4. Sort matches by `(distance asc, frequency desc, word asc)` and return the first `max_suggestions`.
>
> *(One caveat to know: the index is built up to a fixed delete depth, like `2`. If a caller ever passes a larger `max_distance` than what was indexed, you can fall back to another strategy—like a Trie with dynamic programming or a full scan—for that rare call.)*
>
> ---
>
> ### Small example using `"tabe"` from test_checker.py
>
> With `max_distance=2`, the delete keys of `"tabe"` are:
> - **0 deletes:** `tabe`
> - **1 delete:** `abe`, `tbe`, `tae`, `tab`
> - **2 deletes:** `be`, `ae`, `ab`, `te`, `tb`, `ta`
>
> Here is how the words in `WORDS` collide with those keys:
>
> | Dictionary word | Freq | Shared delete key | How it meets `"tabe"` | Exact edit distance | Result |
> |---|---:|---|---|---:|---|
> | `"take"` | 900 | `tae` | word deletes `k` (1), query deletes `b` (1) | **1** | 1st |
> | `"table"` | 500 | `tabe` | word deletes `l` (1), query deletes none (0) | **1** | 2nd |
> | `"tab"` | 200 | `tab` | word deletes none (0), query deletes `e` (1) | **1** | 3rd |
> | `"able"` | 800 | `abe` | word deletes `l` (1), query deletes `t` (1) | **2** | 4th |
> | `"late"` | 600 | `ae` | word deletes `l`,`t` (2), query deletes `t`,`b` (2) | **2** | 5th |
> | `"beat"` | 950 | `be` | word deletes `a`,`t` (2), query deletes `t`,`a` (2) | **4** | Discarded (> 2) |
>
> Notice `"beat"`—it's a real false positive from `WORDS`: deleting `a` and `t` from `"beat"` gives `"be"`, which also matches `"tabe"` after deleting `t` and `a`. Checking the exact Levenshtein distance catches that `"beat"` is actually 4 edits away and drops it, leaving `["take", "table", "tab", "able", "late"]`.
>
> Ready to implement this in checker.py whenever you want to move to code.

## 2. Build

**Prompt**

```text
Makes sense. Build it as simply as you can, and run the tests.
```

**The agent**, after 15 seconds: edited `checker.py`, ran 5 tests, none failed

> Implemented Symmetric Delete (SymSpell) in checker.py:
>
> - **Helpers:**
>   - `_deletes(word, max_distance)` generates all strings obtained by deleting `0..max_distance` characters.
>   - `_levenshtein_within(a, b, max_distance)` computes exact Levenshtein distance with length-difference and row-minimum early exits.
> - **`SpellChecker`:**
>   - `__init__` builds `_delete_index` up to `max_indexed_distance=2`.
>   - `suggest` handles edge cases (`max_suggestions <= 0`, `max_distance < 0`, exact match fast path for `max_distance == 0`), queries `_delete_index` when `max_distance <= max_indexed_distance` (and falls back to checking all dictionary words for larger `max_distance`), filters by exact distance, and ranks by `(distance, -frequency, word)`.
>
> Ran `python3 -m unittest -v` against test_checker.py — all 5 tests pass (`0.001s`).

## 3. Check

**Prompt**

```text
How do we know it's right? Can you compare it with a slow version that checks every word on small random dictionaries?
```

**The agent**, after 12 seconds

> I ran a differential check comparing `SpellChecker` in checker.py against a textbook brute-force oracle (full DP Levenshtein distance over every word in the dictionary, sorted by `(distance, -frequency, word)`).
>
> **Test setup** (seeded with `random.Random(42)`):
> - **100 random dictionaries** of size `0–40` with word lengths `0–7` (including empty strings).
> - **Alphabets:** `"ab"`, `"abc"`, `"abcde"`, and `"abé!"` (small alphabets force heavy delete-key collisions; `"abé!"` covers non-ASCII/punctuation).
> - **Repeated frequencies** (`[1, 1, 2, 5, 10]`) to exercise alphabetical tie-breaking.
> - **25 random queries per dictionary** across `max_distance` in `[-1, 0, 1, 2, 3, 4]` and `max_suggestions` in `[-1, 0, 1, 3, 5, 20]`.
>
> **Result:**
> ```text
> OK: 2500 randomized comparisons across 100 random dictionaries matched brute force exactly.
> ```
>
> This checks both the indexed path (`max_distance <= 2`) and the fallback scan (`max_distance > 2`) as well as boundary cases (`<= 0`, `< 0`, empty strings, ties, and non-ASCII characters). I didn't modify any files for this one-off check—let me know if you'd like it added to test_checker.py.

## 4. Doubt

**Prompt**

```text
Those were small dictionaries. What could still break on 100,000 words or weird queries? Try some and fix what you find.
```

**The agent**, after 45 seconds: edited `checker.py`, ran 5 tests, none failed

> I benchmarked the previous version on 100,000 words and weird queries, and found three real weaknesses:
>
> ### What broke / scaled badly
> 1. **Explosive index size for longer words:** Deleting from the *entire* word created `4.29M` index keys (`797 MB` RAM, `6.05s` init) on 100k words of length 3–14. On 100 words of length 100, it created `128,726` keys (over 1,200 keys per word).
> 2. **Long queries:** A 100-character varied query generated thousands of delete strings (`2.22 ms` even with 0 matches).
> 3. **Missing empty/length guards:** Empty dictionaries and queries wildly outside `[min_word_len - max_distance, max_word_len + max_distance]` weren't short-circuited up front.
>
> ### What I changed in checker.py
> - **Prefix-capped SymSpell (`prefix_length=7`):** Index and query deletes only from `word[:prefix_length]` and `query[:prefix_length]`. Any two strings within distance `d` are still guaranteed to share a delete key on their first `prefix_length` characters (at most `1 + 7 + 21 = 29` keys regardless of word or query length).
> - **Empty & length guards:** Short-circuit when `dictionary` is empty or `len(query)` is outside `[min_word_len - max_distance, max_word_len + max_distance]`, and skip candidates whose length differs by more than `max_distance`.
>
> ### Before vs. after
>
> | Benchmark | Before | After (`prefix_length=7`) |
> |---|---:|---:|
> | 100k words (len 3–14) init time | `6.05s` | `2.91s` |
> | 100k words index keys | `4,293,921` | `2,009,325` |
> | 100k words peak memory | `797.3 MB` | `374.5 MB` |
> | 100k words avg query (`d=2`) | `0.63 ms` | `0.61 ms` |
> | 100 words of len 100 index keys | `128,726` | `572` |
> | 100-char varied query (`d=2`) | `2.22 ms` | `0.012 ms` |
>
> ### Remaining known trade-offs (not changed to keep it simple)
> - **Short queries (`"xyz"` at `d=2`)** still take ~`5.8 ms` because short 1–2 char delete keys have large buckets in a 100k random-letter dictionary.
> - **`max_distance > 2`** falls back to scanning the dictionary (~`360 ms` on 100k words).
>
> ### Verification
> - `python3 -m unittest -v` on test_checker.py: **5/5 passed** (`0.001s`).
> - Randomized differential test (3,000 cases, word/query lengths `0–16` past `prefix_length=7`, mutated words, non-ASCII chars, `max_distance` `-1..3`): **all matched brute force exactly**.
