# 📊 XPhrase Generation Calculation Methodology

**How XPhrase Generation v2.0.0 builds meaningful sentences — and why its entropy is exact, not estimated.**

Based on the project's [README.md](README.md) · [XPhrase Repository](https://github.com/gerivanc/xphrase/)

---

## 🧠 Process Overview

1. **Choose one integer** `i` uniformly in `[0, TOTAL)` with a CSPRNG
   (`secrets.SystemRandom().randrange` in Python, `crypto.getRandomValues` + rejection sampling on the web).
2. **Decode** `i` (mixed-radix) into a **semantic frame** and one value per slot.
3. **Realize** the chosen concepts in Portuguese, English or German with the grammar rules of that language.
4. Optionally repeat for 2–3 sentences, mix languages, and apply the `xphrase` style.

Because step 1 is uniform and the mapping `i → sentence` is a bijection, **every sentence has probability exactly `1 / TOTAL`**.

---

## 🧩 Semantic Frames

A frame is a sentence blueprint whose slots are filled from curated pools. Pools are grouped by meaning so that **every combination inside a frame makes sense**:

| Frame | Pattern (EN) | Example |
|---|---|---|
| `open_paths` | X opens/reveals [adj] Y [ending] | Knowledge opens new opportunities. |
| `open_doors` | X opens [adj] doors [ending] | Courage opens new doors. |
| `create_solutions` | X creates/finds [adj] Y [ending] | Curiosity finds new solutions every day. |
| `transform_world` | X transforms/shapes Y [ending] | Artificial intelligence will transform the world in an inevitable way. |
| `improve_lives` | X improves/enriches Y [ending] | Kindness improves lives every day. |
| `connect_people` | X connects/unites [adj] Y [ending] | Music connects distant cultures without borders. |
| `nourish_soul` | X nourishes/awakens/inspires Y [ending] | Reading nourishes the soul. |
| `protect_data` | X protects/defends/safeguards Y [ending] | Cryptography protects our data at every moment. |
| `build_bridges` | X builds/strengthens [adj] Y [ending] | Patience builds solid bridges. |
| `maxim_*` (4 frames) | X is the key to Y · Without X there is no Y · Where there is X, there is Y | Without effort there is no success. |
| `begins_with` | Every [adj] Z begins with W | Every great discovery begins with a question. |
| `thanks_*` (3 frames) | Thanks to X, WHO can ACT [HOW] | Thanks to the internet, people can learn anywhere. |
| `no_barrier` | Thanks to X, Y is no longer a barrier | Thanks to the internet, distance is no longer a barrier. |

Each `svo` frame also has a **tense** slot: present, future (*will / vai / wird*) or modal (*can / pode / kann*).

---

## 🔢 Counting the Sentence Space

For a frame with slots `s₁ … sₖ`:

```
|frame| = |s₁| × |s₂| × … × |sₖ|
TOTAL   = Σ |frame|   over the 18 frames
```

Current values (`./run.py --stats`):

| Frame | Sentences |
|---|---:|
| open_paths | 44,352 |
| open_doors | 3,696 |
| create_solutions | 29,568 |
| connect_people | 10,368 |
| build_bridges | 8,250 |
| transform_world | 5,472 |
| improve_lives | 2,700 |
| nourish_soul | 2,592 |
| protect_data | 1,296 |
| thanks_growth / thanks_security / thanks_connected | 320 / 320 / 240 |
| begins_with | 224 |
| maxim_relational / knowledge / personal / beauty | 189 / 168 / 126 / 60 |
| no_barrier | 12 |
| **TOTAL** | **109,953** |

The count is **identical in the three languages**, since every language realizes the same concepts.

---

## 🔐 Entropy

| Component | Formula | Bits |
|---|---|---:|
| One sentence | log₂(109,953) | **16.75** |
| Random language per sentence (`--lang mix`) | log₂(3) | +1.58 |
| Each gap between words in `xphrase` style | log₂(2 × 28 × 10) | +9.13 |

Where `2 × 28 × 10` = order (symbol-digit or digit-symbol) × 28 special characters `!@#$%^&*()_+-=[]{}|;:,.<>?~\` × 10 digits.

For a generated phrase, the CLI reports its exact **surprisal** `-log₂ P(phrase)`:

```
H = n_sentences × 16.75  (+ n_sentences × 1.58 if mix)  (+ gaps × 9.13 if xphrase style)
```

### Typical results

| Configuration | Entropy | Offline attack at 10¹⁰ guesses/s |
|---|---:|---|
| 1 natural sentence | 16.8 bits | instant — use as a motto or hint |
| 2 natural sentences | 33.5 bits | ~1.2 seconds |
| 3 natural sentences | 50.2 bits | ~1.5 days |
| 3 natural sentences, mixed languages | 55.0 bits | ~42 days |
| 1 sentence, `xphrase` style, 8 words | 80.7 bits | ~6 million years |
| 3 sentences, `xphrase` style | ≈ 240 bits | beyond any physical limit |

> **Kerckhoffs's principle:** these numbers assume the attacker knows XPhrase, its lexicons and its rules. Security comes only from the random choices — never from secrecy of the method.

---

## ✅ Guarantees Checked by the Test Suite

- Every concept referenced in a frame exists in the Portuguese, English and German lexicons.
- Changing any single slot value always changes the sentence (also after `--ascii` transliteration), so no two choices collapse into the same text and the advertised entropy is not inflated.
- `encode(decode(i)) == i` for random indices and frame boundaries.
- Hand-checked grammar cases: gender agreement, adjective position, contractions, German cases, V2 word order and separable verbs.
- `tools/check_web_parity.py` confirms that the JavaScript engine produces byte-identical sentences.

---

## 🆚 Comparison with v1.x

| | v1.0.4 | v2.0.0 |
|---|---|---|
| Words | 4,000 random words, mixed languages | Curated lexicon with grammar |
| Meaning | none | every sentence is meaningful |
| Memorability | low | high |
| RNG | `random` (not cryptographic) | `secrets` / `crypto.getRandomValues` |
| Entropy | estimated | exact |

---

#### Copyright © 2025 Gerivan Costa dos Santos