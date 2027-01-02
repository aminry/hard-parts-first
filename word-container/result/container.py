from collections import deque


class _Node:
    __slots__ = ("children", "fail", "is_word", "has_shorter_word")

    def __init__(self) -> None:
        self.children: dict[str, _Node] = {}
        self.fail: _Node | None = None
        self.is_word: bool = False
        self.has_shorter_word: bool = False


def find_containers(words: list[str]) -> list[str]:
    """Return every word in `words` that contains a strictly shorter word from `words` as a substring.

    Preserves the order words appear in the input.
    """
    unique = set(words)
    if not unique:
        return []
    if "" in unique:
        return [w for w in words if w]

    min_len = min(len(w) for w in unique)
    max_len = max(len(w) for w in unique)
    if min_len == max_len:
        return []

    # 1. Build a trie of words strictly shorter than the longest word.
    #    Longest words can never be a proper substring of another word.
    root = _Node()
    for word in unique:
        if len(word) == max_len:
            continue
        node = root
        for ch in word:
            node = node.children.setdefault(ch, _Node())
        node.is_word = True

    # 2. Build failure links with BFS (Aho–Corasick).
    #    `has_shorter_word` is True when any strictly shorter suffix of the
    #    current prefix is itself a complete word in the trie.
    queue: deque[_Node] = deque()
    for child in root.children.values():
        child.fail = root
        queue.append(child)

    while queue:
        node = queue.popleft()
        for ch, child in node.children.items():
            f = node.fail
            while f is not None and ch not in f.children:
                f = f.fail
            child.fail = f.children[ch] if f is not None else root
            child.has_shorter_word = child.fail.is_word or child.fail.has_shorter_word
            queue.append(child)

    # 3. Scan each unique word through the automaton.
    #    Every substring of `word` is a suffix of some prefix of `word`.
    matched: set[str] = set()
    for word in unique:
        node = root
        in_trie = len(word) < max_len
        last = len(word) - 1
        for i, ch in enumerate(word):
            while node is not root and ch not in node.children:
                node = node.fail
            node = node.children.get(ch, root)
            if node.has_shorter_word or ((not in_trie or i < last) and node.is_word):
                matched.add(word)
                break

    # 4. Emit matching words in the original input order (handling duplicates).
    return [w for w in words if w in matched]
