"""
XPhrase Generation - grammar engine

How it works
------------
1. Every meaningful sentence the generator can produce has a unique integer
   index in [0, TOTAL_SENTENCES). The index is decoded (mixed radix) into a
   semantic frame plus one value per slot (subject, verb, object...).
2. The chosen concepts are realized in Portuguese, English or German by a
   small rule-based grammar: gender/number agreement, adjective position,
   contractions (do/da, ao/à), German cases (Genitiv after "Dank", Dativ after
   "mit"), V2 word order, separable verbs and verb-final infinitives.
3. The index is drawn with a cryptographically secure RNG (`secrets`), so each
   sentence is exactly equiprobable and the entropy is exactly
   log2(TOTAL_SENTENCES) bits per sentence - no guesswork.
"""

import math
import secrets
import unicodedata
from typing import Any, Dict, List, Optional, Tuple

from .data.frames import FRAMES, SLOT_ORDER
from .data.english_words import ENGLISH
from .data.portuguese_words import PORTUGUESE
from .data.german_words import GERMAN

LEXICONS = {"en": ENGLISH, "pt": PORTUGUESE, "de": GERMAN}
LANGUAGES = ["pt", "en", "de"]
LANGUAGE_NAMES = {"pt": "Português", "en": "English", "de": "Deutsch"}
LANGUAGE_ALIASES = {
    "pt": "pt", "portuguese": "pt", "portugues": "pt", "português": "pt", "br": "pt",
    "en": "en", "english": "en", "ingles": "en", "inglês": "en",
    "de": "de", "german": "de", "deutsch": "de", "alemao": "de", "alemão": "de",
    "mix": "mix", "mixed": "mix", "random": "mix",
}

SPECIAL_CHARACTERS = "!@#$%^&*()_+-=[]{}|;:,.<>?~\\"
DIGITS = "0123456789"
STYLES = ["natural", "xphrase"]

Choice = Dict[str, Optional[str]]


# ---------------------------------------------------------------------------
# Combinatorics
# ---------------------------------------------------------------------------
def frame_size(frame: Dict[str, Any]) -> int:
    """Number of distinct sentences a frame can produce."""
    size = 1
    for slot in SLOT_ORDER[frame["type"]]:
        size *= len(frame["slots"][slot])
    return size


FRAME_SIZES = [frame_size(f) for f in FRAMES]
TOTAL_SENTENCES = sum(FRAME_SIZES)
BITS_PER_SENTENCE = math.log2(TOTAL_SENTENCES)
SEPARATOR_OPTIONS = 2 * len(SPECIAL_CHARACTERS) * len(DIGITS)  # symbol+digit or digit+symbol


def decode(index: int) -> Tuple[Dict[str, Any], Choice]:
    """Map an integer in [0, TOTAL_SENTENCES) to (frame, slot choices)."""
    if not 0 <= index < TOTAL_SENTENCES:
        raise ValueError("index must be in [0, %d)" % TOTAL_SENTENCES)
    for frame, size in zip(FRAMES, FRAME_SIZES):
        if index < size:
            choice = {}  # type: Choice
            for slot in reversed(SLOT_ORDER[frame["type"]]):
                pool = frame["slots"][slot]
                index, pos = divmod(index, len(pool))
                choice[slot] = pool[pos]
            return frame, choice
        index -= size
    raise AssertionError("unreachable")


def encode(frame_id: str, choice: Choice) -> int:
    """Inverse of decode(): index of a given frame + slot choices."""
    offset = 0
    for frame, size in zip(FRAMES, FRAME_SIZES):
        if frame["id"] == frame_id:
            index = 0
            for slot in SLOT_ORDER[frame["type"]]:
                pool = frame["slots"][slot]
                index = index * len(pool) + pool.index(choice.get(slot))
            return offset + index
        offset += size
    raise KeyError(frame_id)


# ---------------------------------------------------------------------------
# Realizers
# ---------------------------------------------------------------------------
def _join(parts: List[Optional[str]]) -> str:
    return " ".join(p for p in parts if p)


def _finish(text: str) -> str:
    return text[:1].upper() + text[1:] + "."


def _realize_en(ftype: str, c: Choice) -> str:
    L = ENGLISH
    if ftype == "svo":
        verb = L["verbs"][c["verb"]]
        vp = {"present": verb[0], "future": "will " + verb[1], "can": "can " + verb[1]}[c["tense"]]
        obj = L["objects"][c["obj"]]
        o = _join([L["adjectives"][c["adj"]], obj["n"]]) if c["adj"] else obj.get("np", obj.get("n"))
        end = L["ends"][c["end"]] if c["end"] else None
        return _join([L["nouns"][c["subj"]], vp, o, end])
    if ftype == "maxim":
        x, y = L["nouns"][c["x"]], L["nouns"][c["y"]]
        return {"key": "%s is the key to %s" % (x, y),
                "without": "without %s there is no %s" % (x, y),
                "where": "where there is %s, there is %s" % (x, y)}[c["form"]]
    if ftype == "begins":
        adj = L["adjectives"][c["adj"]] if c["adj"] else None
        return _join(["every", adj, L["z"][c["z"]], "begins with", L["w"][c["w"]]])
    if ftype == "thanks":
        how = L["hows"][c["how"]] if c["how"] else None
        return _join(["thanks to %s," % L["nouns"][c["x"]], L["who"][c["who"]], "can",
                      L["acts"][c["act"]], how])
    if ftype == "barrier":
        return "thanks to %s, %s is no longer a barrier" % (L["nouns"][c["x"]], L["barriers"][c["y"]])
    raise ValueError(ftype)


_PT_DE = {"o": "do", "a": "da"}
_PT_A = {"o": "ao", "a": "à"}


def _realize_pt(ftype: str, c: Choice) -> str:
    L = PORTUGUESE
    if ftype == "svo":
        art, noun = L["nouns"][c["subj"]]
        verb = L["verbs"][c["verb"]]
        vp = {"present": verb[0], "future": "vai " + verb[1], "can": "pode " + verb[1]}[c["tense"]]
        obj = L["objects"][c["obj"]]
        if c["adj"]:
            adj = L["adjectives"][c["adj"]]
            form = adj[obj["g"] + "p"]
            o = _join([form, obj["n"]]) if adj["pos"] == "pre" else _join([obj["n"], form])
        else:
            o = obj.get("np", obj.get("n"))
        end = L["ends"][c["end"]] if c["end"] else None
        return _join([art, noun, vp, o, end])
    if ftype == "maxim":
        xa, x = L["nouns"][c["x"]]
        ya, y = L["nouns"][c["y"]]
        return {"key": "%s %s é a chave %s %s" % (xa, x, _PT_DE[ya], y),
                "without": "sem %s não há %s" % (x, y),
                "where": "onde há %s, há %s" % (x, y)}[c["form"]]
    if ftype == "begins":
        z = L["z"][c["z"]]
        det = "todo" if z["g"] == "m" else "toda"
        if c["adj"]:
            adj = L["adjectives"][c["adj"]]
            form = adj[z["g"] + "s"]
            np = _join([form, z["n"]]) if adj["pos"] == "pre" else _join([z["n"], form])
        else:
            np = z["n"]
        return _join([det, np, "começa com", L["w"][c["w"]]])
    if ftype == "thanks":
        art, noun = L["nouns"][c["x"]]
        how = L["hows"][c["how"]] if c["how"] else None
        return _join(["graças %s %s," % (_PT_A[art], noun), L["who"][c["who"]], "podem",
                      L["acts"][c["act"]], how])
    if ftype == "barrier":
        art, noun = L["nouns"][c["x"]]
        yart, y = L["barriers"][c["y"]]
        return "graças %s %s, %s %s já não é uma barreira" % (_PT_A[art], noun, yart, y)
    raise ValueError(ftype)


_DE_GENDER = {"der": "m", "die": "f", "das": "n"}
_DE_GEN_ART = {"m": "des", "f": "der", "n": "des"}
_DE_ZU = {"m": "zum", "f": "zur", "n": "zum"}
_DE_KEIN = {"m": "keinen", "f": "keine", "n": "kein"}
_DE_JEDER = {"m": "jeder", "f": "jede", "n": "jedes"}


def _de_noun(entry: List[str]) -> Tuple[str, str, str, str]:
    """Return (article, nominative, genitive noun form, gender)."""
    art, nom = entry[0], entry[1]
    gen = entry[2] if len(entry) > 2 else nom
    return art, nom, gen, _DE_GENDER[art]


def _realize_de(ftype: str, c: Choice) -> str:
    L = GERMAN
    if ftype == "svo":
        art, nom, _gen, _g = _de_noun(L["nouns"][c["subj"]])
        verb = L["verbs"][c["verb"]]
        obj = L["objects"][c["obj"]]
        if c["adj"]:
            o, definite = _join([L["adjectives"][c["adj"]], obj["n"]]), False
        else:
            o, definite = obj.get("np", obj.get("n")), bool(obj.get("def"))
        end = L["ends"][c["end"]] if c["end"] else None
        # Definite objects precede the adverbial; indefinite ones follow it.
        middle = [o, end] if definite else [end, o]
        if c["tense"] == "present":
            sep = verb[2] if len(verb) > 2 else None
            return _join([art, nom, verb[0]] + middle + [sep])
        aux = "wird" if c["tense"] == "future" else "kann"
        return _join([art, nom, aux] + middle + [verb[1]])
    if ftype == "maxim":
        _xa, x, _xg, _xgen = _de_noun(L["nouns"][c["x"]])
        _ya, y, _yg, g = _de_noun(L["nouns"][c["y"]])
        return {"key": "%s ist der Schlüssel %s %s" % (x, _DE_ZU[g], y),
                "without": "ohne %s gibt es %s %s" % (x, _DE_KEIN[g], y),
                "where": "wo %s ist, ist auch %s" % (x, y)}[c["form"]]
    if ftype == "begins":
        z = L["z"][c["z"]]
        adj = L["adjectives"][c["adj"]] if c["adj"] else None
        return _join([_DE_JEDER[z["g"]], adj, z["n"], "beginnt mit", L["w"][c["w"]]])
    if ftype == "thanks":
        _art, _nom, gen, g = _de_noun(L["nouns"][c["x"]])
        how = L["hows"][c["how"]] if c["how"] else None
        # No comma after a fronted adverbial in German; finite verb in 2nd position.
        return _join(["dank", _DE_GEN_ART[g], gen, "können", L["who"][c["who"]], how,
                      L["acts"][c["act"]]])
    if ftype == "barrier":
        _art, _nom, gen, g = _de_noun(L["nouns"][c["x"]])
        yart, y = L["barriers"][c["y"]]
        return "dank %s %s ist %s %s keine Barriere mehr" % (_DE_GEN_ART[g], gen, yart, y)
    raise ValueError(ftype)


_REALIZERS = {"en": _realize_en, "pt": _realize_pt, "de": _realize_de}


def realize(index: int, lang: str) -> str:
    """Return the sentence number `index` in language `lang` ('pt', 'en', 'de')."""
    frame, choice = decode(index)
    return _finish(_REALIZERS[lang](frame["type"], choice))


# ---------------------------------------------------------------------------
# Output helpers
# ---------------------------------------------------------------------------
_GERMAN_ASCII = {"ä": "ae", "ö": "oe", "ü": "ue", "Ä": "Ae", "Ö": "Oe", "Ü": "Ue", "ß": "ss"}


def to_ascii(text: str) -> str:
    """Transliterate to plain ASCII (ä->ae, ß->ss, ç->c, ã->a ...)."""
    for src, dst in _GERMAN_ASCII.items():
        text = text.replace(src, dst)
    decomposed = unicodedata.normalize("NFKD", text)
    return "".join(ch for ch in decomposed if not unicodedata.combining(ch))


def tokenize(sentence: str) -> List[str]:
    """Words of a sentence without the sentence punctuation."""
    return [w.strip(".,") for w in sentence.split() if w.strip(".,")]


def humanize_seconds(seconds: float) -> str:
    """Readable duration for crack-time estimates."""
    units = [("years", 365.25 * 86400), ("days", 86400), ("hours", 3600),
             ("minutes", 60), ("seconds", 1)]
    if seconds < 1:
        return "less than a second"
    for name, size in units:
        if seconds >= size:
            value = seconds / size
            if name == "years" and value >= 1e6:
                return "%.1e years" % value
            return "%s %s" % (format(round(value, 1), ",g"), name)
    return "%.0f seconds" % seconds


def normalize_language(lang: Optional[str]) -> str:
    key = (lang or "pt").strip().lower()
    if key not in LANGUAGE_ALIASES:
        raise ValueError("unknown language %r (use pt, en, de or mix)" % lang)
    return LANGUAGE_ALIASES[key]
