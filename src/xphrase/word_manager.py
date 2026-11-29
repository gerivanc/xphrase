"""
WordManager - access to the lexicons (kept for backward compatibility).

Since v2.0.0 phrases are built by the grammar engine (grammar.py); this class
still offers random words and separators for anyone using the v1 API.
"""
import secrets
from typing import Dict, List, Optional

from xphrase.data.english_words import ENGLISH, ENGLISH_WORDS
from xphrase.data.german_words import GERMAN, GERMAN_WORDS
from xphrase.data.portuguese_words import PORTUGUESE, PORTUGUESE_WORDS
from xphrase.grammar import DIGITS, SPECIAL_CHARACTERS

_rng = secrets.SystemRandom()


class WordManager:
    def __init__(self) -> None:
        self.language_pools = {
            "english": ENGLISH_WORDS,
            "german": GERMAN_WORDS,
            "portuguese": PORTUGUESE_WORDS,
        }  # type: Dict[str, List[str]]
        self.lexicons = {"english": ENGLISH, "german": GERMAN, "portuguese": PORTUGUESE}

    def get_random_word(self, language: Optional[str] = None) -> str:
        """Random word from the given language, or from any language."""
        if language not in self.language_pools:
            language = _rng.choice(list(self.language_pools))
        return _rng.choice(self.language_pools[language])

    def get_special_characters(self) -> str:
        return SPECIAL_CHARACTERS

    def get_digits(self) -> str:
        return DIGITS

    def get_separator(self) -> str:
        """Random separator: one special character followed by one digit."""
        return _rng.choice(SPECIAL_CHARACTERS) + _rng.choice(DIGITS)
