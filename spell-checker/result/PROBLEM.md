# Spell Checker

You get a dictionary mapping words to their positive integer frequencies, and a query string that may be misspelled.

Write `SpellChecker` in `checker.py`:

- `SpellChecker(dictionary)` loads the dictionary once.
- `suggest(query, max_distance=2, max_suggestions=5)` returns up to `max_suggestions` words from the dictionary within `max_distance` Levenshtein edits of `query`.

Rules:

- One edit is inserting, deleting, or substituting a single character.
- Rank matches by edit distance ascending, then frequency descending, then alphabetically ascending.
- An exact match has distance 0 and ranks first.
- If `max_suggestions <= 0` or `max_distance < 0`, return `[]`.

The dictionary can have 100,000 words, and `suggest` is called repeatedly as a user types.
Your code also gets dictionaries and queries that aren't in `test_checker.py`.
