#!/usr/bin/env python3
"""
Unit tests for XPhrase Generation v2.0.0
"""
import io
import math
import os
import random
import re
import sys
import unittest
from contextlib import redirect_stdout

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SRC_PATH = os.path.join(PROJECT_ROOT, "src")
if SRC_PATH not in sys.path:
    sys.path.insert(0, SRC_PATH)

from xphrase import grammar  # noqa: E402
from xphrase.data.frames import FRAMES, SLOT_ORDER  # noqa: E402
from xphrase.main import XPhraseGenerator, main  # noqa: E402
from xphrase.word_manager import WordManager  # noqa: E402

LANGS = ["pt", "en", "de"]
SEP_RE = r"(?:[%s][0-9]|[0-9][%s])" % ((re.escape(grammar.SPECIAL_CHARACTERS),) * 2)

# Which lexicon table resolves each slot of each frame type.
TABLES = {
    "svo": {"subj": "nouns", "verb": "verbs", "adj": "adjectives", "obj": "objects",
            "end": "ends"},
    "maxim": {"x": "nouns", "y": "nouns"},
    "begins": {"adj": "adjectives", "z": "z", "w": "w"},
    "thanks": {"x": "nouns", "who": "who", "act": "acts", "how": "hows"},
    "barrier": {"x": "nouns", "y": "barriers"},
}


def sentence(frame_id, lang, **choice):
    return grammar.realize(grammar.encode(frame_id, choice), lang)


class SeededRandom(random.Random):
    """Deterministic RNG with the randrange() API used by the generator."""


class TestLexiconIntegrity(unittest.TestCase):
    def test_every_concept_exists_in_every_language(self):
        for frame in FRAMES:
            for slot, table in TABLES[frame["type"]].items():
                for concept in frame["slots"][slot]:
                    if concept is None:
                        continue
                    for lang in LANGS:
                        self.assertIn(concept, grammar.LEXICONS[lang][table],
                                      "%s/%s/%s missing in %s" % (frame["id"], slot, concept, lang))

    def test_adjectives_only_with_adjectivable_objects(self):
        for frame in FRAMES:
            if frame["type"] == "svo" and frame["slots"]["adj"] != [None]:
                for obj in frame["slots"]["obj"]:
                    for lang in LANGS:
                        self.assertIn("n", grammar.LEXICONS[lang]["objects"][obj])
                    self.assertIn("g", grammar.LEXICONS["pt"]["objects"][obj])

    def test_slot_values_realize_distinctly(self):
        """Different choices in a slot must never produce the same sentence.
        Otherwise the real entropy would be lower than the advertised one."""
        for frame in FRAMES:
            slots = SLOT_ORDER[frame["type"]]
            base = {s: frame["slots"][s][0] for s in slots}
            for slot in slots:
                for lang in LANGS:
                    for transform in (lambda t: t, grammar.to_ascii):
                        seen = set()
                        for value in frame["slots"][slot]:
                            text = transform(sentence(frame["id"], lang, **dict(base, **{slot: value})))
                            self.assertNotIn(text, seen, "%s/%s duplicates in %s" % (frame["id"], slot, lang))
                            seen.add(text)

    def test_no_duplicate_concepts_inside_pools(self):
        for frame in FRAMES:
            for slot, pool in frame["slots"].items():
                self.assertEqual(len(pool), len(set(pool)), "%s/%s" % (frame["id"], slot))


class TestCombinatorics(unittest.TestCase):
    def test_total_is_sum_of_frames(self):
        self.assertEqual(grammar.TOTAL_SENTENCES, sum(grammar.FRAME_SIZES))
        self.assertGreater(grammar.TOTAL_SENTENCES, 100000)
        self.assertAlmostEqual(grammar.BITS_PER_SENTENCE, math.log2(grammar.TOTAL_SENTENCES))

    def test_encode_decode_roundtrip(self):
        rng = random.Random(42)
        samples = [0, grammar.TOTAL_SENTENCES - 1] + [rng.randrange(grammar.TOTAL_SENTENCES)
                                                      for _ in range(2000)]
        for index in samples:
            frame, choice = grammar.decode(index)
            self.assertEqual(grammar.encode(frame["id"], choice), index)

    def test_out_of_range(self):
        with self.assertRaises(ValueError):
            grammar.decode(grammar.TOTAL_SENTENCES)
        with self.assertRaises(ValueError):
            grammar.decode(-1)

    def test_every_frame_boundary_realizes(self):
        offset = 0
        for size in grammar.FRAME_SIZES:
            for index in (offset, offset + size - 1):
                for lang in LANGS:
                    text = grammar.realize(index, lang)
                    self.assertTrue(text[0].isupper() and text.endswith("."))
                    self.assertNotIn("  ", text)
            offset += size


class TestGrammar(unittest.TestCase):
    def test_knowledge_opens_new_opportunities(self):
        c = dict(subj="knowledge", tense="present", verb="open", adj="new", obj="opportunities", end=None)
        self.assertEqual(sentence("open_paths", "pt", **c), "O conhecimento abre novas oportunidades.")
        self.assertEqual(sentence("open_paths", "en", **c), "Knowledge opens new opportunities.")
        self.assertEqual(sentence("open_paths", "de", **c), "Das Wissen öffnet neue Chancen.")

    def test_ai_will_transform_the_world(self):
        c = dict(subj="ai", tense="future", verb="transform", adj=None, obj="the_world", end="inevitable")
        self.assertEqual(sentence("transform_world", "en", **c),
                         "Artificial intelligence will transform the world in an inevitable way.")
        self.assertEqual(sentence("transform_world", "pt", **c),
                         "A inteligência artificial vai transformar o mundo de maneira inevitável.")
        self.assertEqual(sentence("transform_world", "de", **c),
                         "Die künstliche Intelligenz wird die Welt auf unvermeidliche Weise verändern.")

    def test_internet_removes_distance(self):
        c = dict(x="internet", y="distance")
        self.assertEqual(sentence("no_barrier", "de", **c),
                         "Dank des Internets ist die Entfernung keine Barriere mehr.")
        self.assertEqual(sentence("no_barrier", "pt", **c),
                         "Graças à internet, a distância já não é uma barreira.")

    def test_portuguese_agreement_and_position(self):
        c = dict(subj="music", tense="present", verb="connect", adj="distant", obj="hearts", end=None)
        self.assertEqual(sentence("connect_people", "pt", **c), "A música conecta corações distantes.")
        c.update(adj="many", obj="people")
        self.assertEqual(sentence("connect_people", "pt", **c), "A música conecta muitas pessoas.")

    def test_portuguese_contractions(self):
        self.assertEqual(sentence("maxim_personal", "pt", form="key", x="effort", y="success"),
                         "O esforço é a chave do sucesso.")
        self.assertEqual(sentence("maxim_personal", "pt", form="key", x="patience", y="wisdom"),
                         "A paciência é a chave da sabedoria.")
        self.assertTrue(sentence("thanks_growth", "pt", x="knowledge", who="children",
                                 act="grow", how=None).startswith("Graças ao conhecimento,"))

    def test_portuguese_todo_toda(self):
        self.assertEqual(sentence("begins_with", "pt", adj="new", z="project", w="question"),
                         "Todo novo projeto começa com uma pergunta.")
        self.assertEqual(sentence("begins_with", "pt", adj="important", z="idea", w="patience"),
                         "Toda ideia importante começa com paciência.")

    def test_german_cases(self):
        self.assertEqual(sentence("maxim_personal", "de", form="without", x="effort", y="success"),
                         "Ohne Fleiß gibt es keinen Erfolg.")
        self.assertEqual(sentence("maxim_relational", "de", form="without", x="love", y="happiness"),
                         "Ohne Liebe gibt es kein Glück.")
        self.assertEqual(sentence("maxim_personal", "de", form="key", x="patience", y="wisdom"),
                         "Geduld ist der Schlüssel zur Weisheit.")
        self.assertEqual(sentence("begins_with", "de", adj="great", z="dream", w="single_step"),
                         "Jeder große Traum beginnt mit einem einzigen Schritt.")
        self.assertEqual(sentence("begins_with", "de", adj="new", z="project", w="question"),
                         "Jedes neue Projekt beginnt mit einer Frage.")

    def test_german_word_order(self):
        # Separable verb in the present tense
        c = dict(subj="patience", tense="present", verb="build", adj="solid", obj="bridges", end=None)
        self.assertEqual(sentence("build_bridges", "de", **c), "Die Geduld baut solide Brücken auf.")
        c["tense"] = "can"
        self.assertEqual(sentence("build_bridges", "de", **c), "Die Geduld kann solide Brücken aufbauen.")
        # Indefinite object after the adverbial, definite object before it
        c = dict(subj="knowledge", tense="present", verb="open", adj="new", obj="doors", end="every_day")
        self.assertEqual(sentence("open_doors", "de", **c), "Das Wissen öffnet jeden Tag neue Türen.")
        c = dict(subj="music", tense="future", verb="transform", adj=None, obj="the_world", end="forever")
        self.assertEqual(sentence("transform_world", "de", **c), "Die Musik wird die Welt für immer verändern.")
        # V2 after a fronted adverbial, infinitive at the end
        self.assertEqual(sentence("thanks_security", "de", x="mfa", who="users",
                                  act="protect_accounts", how="without_fear"),
                         "Dank der Zwei-Faktor-Authentifizierung können Nutzer ohne Angst ihre Konten schützen.")

    def test_ascii(self):
        self.assertEqual(grammar.to_ascii("Größer träumen, coração, ação"), "Groesser traeumen, coracao, acao")


class TestGenerator(unittest.TestCase):
    def setUp(self):
        self.gen = XPhraseGenerator(rng=SeededRandom(7))

    def test_natural_phrase(self):
        for lang in LANGS:
            text = self.gen.generate_phrase(lang)
            self.assertTrue(text[0].isupper())
            self.assertTrue(text.endswith("."))

    def test_entropy_values(self):
        r = self.gen.generate("pt", sentences=2)
        self.assertAlmostEqual(r.entropy_bits, 2 * grammar.BITS_PER_SENTENCE)
        r = self.gen.generate("mix", sentences=3)
        self.assertAlmostEqual(r.entropy_bits, 3 * (grammar.BITS_PER_SENTENCE + math.log2(3)))
        self.assertEqual(len(r.languages), 3)

    def test_xphrase_style(self):
        r = self.gen.generate("de", style="xphrase")
        words = re.split(SEP_RE, r.text)
        self.assertEqual(words, [w for w in grammar.tokenize(r.sentences[0])][:-1]
                         + [grammar.tokenize(r.sentences[0])[-1][:-1]
                            + grammar.tokenize(r.sentences[0])[-1][-1].upper()])
        self.assertTrue(r.text[-1].isupper())
        gaps = len(words) - 1
        self.assertAlmostEqual(r.entropy_bits,
                               grammar.BITS_PER_SENTENCE + gaps * math.log2(grammar.SEPARATOR_OPTIONS))

    def test_ascii_output(self):
        for _ in range(50):
            text = self.gen.generate_phrase("de", ascii_only=True, sentences=3)
            self.assertTrue(all(ord(ch) < 128 for ch in text), text)

    def test_translate(self):
        t = self.gen.translate(grammar.encode("no_barrier", {"x": "technology", "y": "age"}))
        self.assertEqual(t["en"], "Thanks to technology, age is no longer a barrier.")
        self.assertEqual(t["pt"], "Graças à tecnologia, a idade já não é uma barreira.")
        self.assertEqual(t["de"], "Dank der Technologie ist das Alter keine Barriere mehr.")

    def test_multiple_phrases(self):
        phrases = self.gen.generate_multiple_phrases(5, "en")
        self.assertEqual(len(phrases), 5)

    def test_invalid_arguments(self):
        with self.assertRaises(ValueError):
            self.gen.generate("fr")
        with self.assertRaises(ValueError):
            self.gen.generate("pt", sentences=4)
        with self.assertRaises(ValueError):
            self.gen.generate("pt", style="weird")

    def test_default_rng_is_csprng(self):
        import secrets
        self.assertIsInstance(XPhraseGenerator()._rng, secrets.SystemRandom)


class TestWordManagerCompat(unittest.TestCase):
    def test_v1_api(self):
        wm = WordManager()
        for lang in ["english", "german", "portuguese", None]:
            word = wm.get_random_word(lang)
            self.assertIsInstance(word, str)
            self.assertGreater(len(word), 1)
        sep = wm.get_separator()
        self.assertEqual(len(sep), 2)
        self.assertIn(sep[0], wm.get_special_characters())
        self.assertIn(sep[1], wm.get_digits())


class TestCLI(unittest.TestCase):
    def run_cli(self, *argv):
        out = io.StringIO()
        with redirect_stdout(out):
            main(list(argv))
        return out.getvalue()

    def test_version(self):
        self.assertIn("2.0.0", self.run_cli("--version"))

    def test_count_and_entropy(self):
        out = self.run_cli("--lang", "en", "--count", "3", "--entropy")
        self.assertEqual(out.count("entropy :"), 3)

    def test_translate(self):
        out = self.run_cli("--translate")
        self.assertTrue(out.startswith("PT  "))
        self.assertIn("\nEN  ", out)
        self.assertIn("\nDE  ", out)

    def test_stats(self):
        self.assertIn(format(grammar.TOTAL_SENTENCES, ","), self.run_cli("--stats"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
