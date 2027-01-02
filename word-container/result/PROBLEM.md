# Word Container

You get a list of words.
Write `find_containers(words)` in `container.py`.
It returns every word that contains at least one other word from the list as a proper substring.

Rules:

- "Proper" means strictly shorter, so `"app"` does not contain `"app"`.
- Return matching words in the order they appear in the input.
- Matching is case-sensitive, and words can contain any character.
- Duplicate words are each checked on their own: `["apple", "app", "apple"]` returns `["apple", "apple"]`, and `["app", "app"]` returns `[]`.
- Words may be empty (`""`).

Lists can be large: thousands of words, or long words hundreds of characters long, or both.
Your code also gets inputs that aren't in `test_container.py`.
