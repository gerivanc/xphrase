"""Helpers shared by the lexicon modules."""

# Grammatical metadata keys whose values are not words.
_META_KEYS = {"pos", "g", "def", "sep"}


def collect_words(lexicon):
    """Flatten every word of a lexicon into a sorted list of unique words.

    Used to keep the legacy ENGLISH_WORDS / PORTUGUESE_WORDS / GERMAN_WORDS
    lists (XPhrase <= 1.0.4 API) available.
    """
    words = set()

    def walk(value):
        if isinstance(value, str):
            for token in value.split():
                token = token.strip(",.")
                if len(token) > 1 and token[0].isalpha():
                    words.add(token)
        elif isinstance(value, dict):
            for key, item in value.items():
                if key not in _META_KEYS:
                    walk(item)
        elif isinstance(value, (list, tuple)):
            for item in value:
                walk(item)

    walk(lexicon)
    return sorted(words)
