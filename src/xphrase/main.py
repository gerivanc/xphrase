#!/usr/bin/env python3
"""
XPhrase Generation v2.0.0 - meaningful, memorable and measurable phrases.

Examples
--------
    xphrase                         # 1 phrase in Portuguese
    xphrase --lang en --count 5     # 5 phrases in English
    xphrase --lang de --sentences 2 # 2 German sentences in one passphrase
    xphrase --translate             # the same idea in PT, EN and DE
    xphrase --style xphrase --ascii # classic XPhrase look: O#3conhecimento7!abre...
    xphrase --entropy               # show the exact entropy of each phrase
"""
import argparse
import math
import secrets
import sys
from dataclasses import dataclass, field
from typing import Dict, List, Optional

from xphrase import grammar
from xphrase.grammar import (BITS_PER_SENTENCE, DIGITS, LANGUAGES, SEPARATOR_OPTIONS,
                             SPECIAL_CHARACTERS, STYLES, TOTAL_SENTENCES)
from xphrase.word_manager import WordManager

__version__ = "2.0.0"

MAX_SENTENCES = 3
MAX_COUNT = 20
OFFLINE_RATE = 1e10   # guesses/second - offline attack on a fast hash with GPUs
ONLINE_RATE = 1e3     # guesses/second - throttled online attack


@dataclass
class PhraseResult:
    """A generated phrase and the facts needed to judge its strength."""
    text: str
    languages: List[str]
    indices: List[int]
    style: str
    entropy_bits: float
    sentences: List[str] = field(default_factory=list)

    def __str__(self) -> str:
        return self.text


class XPhraseGenerator:
    """Generates grammatical, meaningful phrases in Portuguese, English and German."""

    def __init__(self, rng: Optional[secrets.SystemRandom] = None) -> None:
        # SystemRandom draws from the OS CSPRNG (os.urandom). A custom RNG with a
        # randrange() method can be injected for reproducible tests.
        self._rng = rng or secrets.SystemRandom()
        self.word_manager = WordManager()

    # -- core ---------------------------------------------------------------
    def random_index(self) -> int:
        return self._rng.randrange(TOTAL_SENTENCES)

    def sentence(self, lang: str = "pt", index: Optional[int] = None) -> str:
        """One meaningful sentence. `index` selects a specific sentence."""
        lang = grammar.normalize_language(lang)
        if lang == "mix":
            lang = LANGUAGES[self._rng.randrange(len(LANGUAGES))]
        return grammar.realize(self.random_index() if index is None else index, lang)

    def generate(self, lang: str = "pt", style: str = "natural", sentences: int = 1,
                 ascii_only: bool = False) -> PhraseResult:
        """Generate a phrase made of 1-3 sentences.

        style="natural" -> "O conhecimento abre novas portas todos os dias."
        style="xphrase" -> words joined by random symbol+digit pairs, last letter
                           uppercase (the classic XPhrase look, much stronger).
        """
        lang = grammar.normalize_language(lang)
        if style not in STYLES:
            raise ValueError("style must be one of %s" % ", ".join(STYLES))
        if not 1 <= sentences <= MAX_SENTENCES:
            raise ValueError("sentences must be between 1 and %d" % MAX_SENTENCES)

        langs, indices, parts = [], [], []
        for _ in range(sentences):
            chosen = lang
            if lang == "mix":
                chosen = LANGUAGES[self._rng.randrange(len(LANGUAGES))]
            index = self.random_index()
            text = grammar.realize(index, chosen)
            if ascii_only:
                text = grammar.to_ascii(text)
            langs.append(chosen)
            indices.append(index)
            parts.append(text)

        bits = sentences * BITS_PER_SENTENCE
        if lang == "mix":
            bits += sentences * math.log2(len(LANGUAGES))

        if style == "natural":
            text = " ".join(parts)
        else:
            words = [w for part in parts for w in grammar.tokenize(part)]
            pieces = []
            for i, word in enumerate(words):
                if i == len(words) - 1:
                    word = word[:-1] + word[-1].upper()
                pieces.append(word)
                if i < len(words) - 1:
                    pieces.append(self._separator())
            text = "".join(pieces)
            bits += (len(words) - 1) * math.log2(SEPARATOR_OPTIONS)

        return PhraseResult(text=text, languages=langs, indices=indices, style=style,
                            entropy_bits=bits, sentences=parts)

    def _separator(self) -> str:
        symbol = SPECIAL_CHARACTERS[self._rng.randrange(len(SPECIAL_CHARACTERS))]
        digit = DIGITS[self._rng.randrange(len(DIGITS))]
        return symbol + digit if self._rng.randrange(2) == 0 else digit + symbol

    # -- convenience API ----------------------------------------------------
    def generate_phrase(self, lang: str = "pt", style: str = "natural", sentences: int = 1,
                        ascii_only: bool = False) -> str:
        return self.generate(lang, style, sentences, ascii_only).text

    def generate_multiple_phrases(self, count: int = 5, lang: str = "pt",
                                  style: str = "natural", sentences: int = 1,
                                  ascii_only: bool = False) -> List[str]:
        return [self.generate_phrase(lang, style, sentences, ascii_only) for _ in range(count)]

    def translate(self, index: Optional[int] = None) -> Dict[str, str]:
        """The same sentence realized in Portuguese, English and German."""
        index = self.random_index() if index is None else index
        return {lang: grammar.realize(index, lang) for lang in LANGUAGES}


# ---------------------------------------------------------------------------
# Reporting
# ---------------------------------------------------------------------------
def strength_label(bits: float) -> str:
    if bits < 28:
        return "weak - memorable motto, not a password"
    if bits < 50:
        return "fair - only behind rate limiting / 2FA"
    if bits < 64:
        return "good"
    if bits < 80:
        return "strong"
    return "excellent - master-password grade"


def entropy_report(result: PhraseResult) -> str:
    combos = 2 ** result.entropy_bits
    return ("  entropy : %.1f bits (%s)\n"
            "  offline : %s to exhaust at 10 billion guesses/s\n"
            "  online  : %s to exhaust at 1,000 guesses/s"
            % (result.entropy_bits, strength_label(result.entropy_bits),
               grammar.humanize_seconds(combos / OFFLINE_RATE),
               grammar.humanize_seconds(combos / ONLINE_RATE)))


def stats_text() -> str:
    lines = ["XPhrase Generation v%s - combinatorial space" % __version__,
             "  frames              : %d" % len(grammar.FRAMES),
             "  distinct sentences  : %s (identical count in PT, EN and DE)"
             % format(TOTAL_SENTENCES, ","),
             "  entropy / sentence  : %.2f bits" % BITS_PER_SENTENCE,
             "  + mixed language    : +%.2f bits per sentence" % math.log2(len(LANGUAGES)),
             "  + xphrase separator : +%.2f bits per gap between words"
             % math.log2(SEPARATOR_OPTIONS),
             "", "  frame                  sentences"]
    for frame, size in zip(grammar.FRAMES, grammar.FRAME_SIZES):
        lines.append("  %-22s %10s" % (frame["id"], format(size, ",")))
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Interactive mode
# ---------------------------------------------------------------------------
def _ask(prompt: str, options: List[str], default: str) -> str:
    while True:
        answer = input("%s [%s] (default %s): " % (prompt, "/".join(options), default)).strip().lower()
        if not answer:
            return default
        if answer in options:
            return answer
        print("  Please choose one of: %s" % ", ".join(options))


def _ask_int(prompt: str, low: int, high: int, default: int) -> int:
    while True:
        answer = input("%s (%d-%d, default %d): " % (prompt, low, high, default)).strip()
        if not answer:
            return default
        try:
            value = int(answer)
            if low <= value <= high:
                return value
        except ValueError:
            pass
        print("  Please enter a number between %d and %d." % (low, high))


def run_interactive_mode(generator: XPhraseGenerator) -> None:
    print("XPhrase Generation v%s - meaningful phrases in PT / EN / DE" % __version__)
    print("=" * 60)
    while True:
        try:
            print("\nOptions:")
            print("1. Generate a phrase")
            print("2. Generate multiple phrases")
            print("3. Same idea in Portuguese, English and German")
            print("4. Show combinatorial statistics")
            print("5. Exit")
            choice = input("\nEnter your choice (1-5): ").strip()
            if choice in ("1", "2"):
                lang = _ask("Language", ["pt", "en", "de", "mix"], "pt")
                style = _ask("Style", STYLES, "natural")
                sentences = _ask_int("Sentences per phrase", 1, MAX_SENTENCES, 1)
                count = 1 if choice == "1" else _ask_int("How many phrases", 2, MAX_COUNT, 5)
                print()
                for i in range(count):
                    result = generator.generate(lang, style, sentences)
                    prefix = "%d. " % (i + 1) if count > 1 else "Generated phrase: "
                    print(prefix + result.text)
                    print(entropy_report(result))
            elif choice == "3":
                for lang, text in generator.translate().items():
                    print("  %s  %s" % (lang.upper(), text))
            elif choice == "4":
                print(stats_text())
            elif choice == "5":
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please enter a number from 1 to 5.")
        except (KeyboardInterrupt, EOFError):
            print("\n\nGoodbye!")
            break


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="xphrase",
        description="XPhrase Generation - meaningful, memorable phrases in Portuguese, "
                    "English and German, with exact entropy.")
    parser.add_argument("--version", action="store_true", help="show version information")
    parser.add_argument("-l", "--lang", default="pt",
                        help="pt (default), en, de or mix (random language per sentence)")
    parser.add_argument("-n", "--count", type=int, default=1,
                        help="number of phrases to generate (1-%d)" % MAX_COUNT)
    parser.add_argument("-s", "--sentences", type=int, default=1,
                        help="sentences per phrase (1-%d); more sentences = more entropy"
                        % MAX_SENTENCES)
    parser.add_argument("--style", choices=STYLES, default="natural",
                        help="natural (readable sentence) or xphrase (symbol+digit separators)")
    parser.add_argument("--ascii", action="store_true",
                        help="transliterate accents (ç->c, ä->ae, ß->ss) for any keyboard")
    parser.add_argument("-t", "--translate", action="store_true",
                        help="show the same sentence in PT, EN and DE")
    parser.add_argument("-e", "--entropy", action="store_true",
                        help="print the exact entropy and crack-time estimate")
    parser.add_argument("--stats", action="store_true",
                        help="print the size of the sentence space and exit")
    parser.add_argument("-i", "--interactive", action="store_true", help="interactive menu")
    return parser


def main(argv: Optional[List[str]] = None) -> None:
    args = build_parser().parse_args(argv)

    if args.version:
        print("XPhrase Generation v%s" % __version__)
        return
    if args.stats:
        print(stats_text())
        return

    generator = XPhraseGenerator()
    if args.interactive:
        run_interactive_mode(generator)
        return

    try:
        lang = grammar.normalize_language(args.lang)
    except ValueError as exc:
        print("Error: %s" % exc)
        sys.exit(1)
    if not 1 <= args.count <= MAX_COUNT:
        print("Error: --count must be between 1 and %d" % MAX_COUNT)
        sys.exit(1)
    if not 1 <= args.sentences <= MAX_SENTENCES:
        print("Error: --sentences must be between 1 and %d" % MAX_SENTENCES)
        sys.exit(1)

    for i in range(args.count):
        if args.translate:
            if i:
                print()
            for code, text in generator.translate().items():
                text = grammar.to_ascii(text) if args.ascii else text
                print("%s  %s" % (code.upper(), text))
            continue
        result = generator.generate(lang, args.style, args.sentences, args.ascii)
        print(result.text)
        if args.entropy:
            print(entropy_report(result))


if __name__ == "__main__":
    main()
