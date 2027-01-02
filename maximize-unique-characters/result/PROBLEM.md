# Maximize Unique Characters

You get a list of words and an alphabet string.
Pick a subset of the words so that together they cover as many unique characters from the alphabet as possible.

Write `max_unique(words, alphabet)` in `words.py`.
It returns a list of the picked words.

Rules:

- No two picked words may share any character.
- Only words made entirely of characters in `alphabet` are usable; ignore empty words and any word containing a character outside `alphabet`.
- Repeated characters inside a single word count once toward coverage (for example, `"noon"` covers 2 unique characters: `n` and `o`).
- Duplicate characters in `alphabet` are ignored.
- If more than one valid subset reaches the maximum unique character count, return any of them.
- If no usable word exists, return `[]`.

Word lists can have dozens or hundreds of words, and `alphabet` can be any set of characters (not just `a-z`).
Your code also gets word lists and alphabets that aren't in `test_words.py`.
