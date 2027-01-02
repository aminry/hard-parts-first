"""Spell checker starter code."""


class SpellChecker:
    def __init__(self, dictionary: dict[str, int]):
        self.dictionary = dict(dictionary)

    def suggest(
        self,
        query: str,
        max_distance: int = 2,
        max_suggestions: int = 5,
    ) -> list[str]:
        """Return up to max_suggestions words within max_distance edits of query.

        Ranked by edit distance ascending, frequency descending, word ascending.
        """
        raise NotImplementedError
