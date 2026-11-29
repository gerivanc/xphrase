"""
Data module for XPhrase Generation
Lexicons for English, German and Portuguese plus language-independent frames.
"""

__version__ = "2.0.0"

from .english_words import ENGLISH, ENGLISH_WORDS
from .german_words import GERMAN, GERMAN_WORDS
from .portuguese_words import PORTUGUESE, PORTUGUESE_WORDS
from .frames import FRAMES, SLOT_ORDER, TENSES

__all__ = ["ENGLISH", "GERMAN", "PORTUGUESE", "ENGLISH_WORDS", "GERMAN_WORDS",
           "PORTUGUESE_WORDS", "FRAMES", "SLOT_ORDER", "TENSES"]
