"""
XPhrase Generation - meaningful phrase generator
Grammatical, memorable sentences in Portuguese, English and German,
drawn with a CSPRNG and with exactly measurable entropy.
"""

__version__ = "2.0.0"

from .main import main, XPhraseGenerator, PhraseResult
from .word_manager import WordManager

__all__ = ["main", "XPhraseGenerator", "PhraseResult", "WordManager"]
