# 🧩 XPHRASE GENERATION

<p align="center">
  <img src="docs/xphrase-banner.png" alt="XPhrase Generation - meaningful phrases in Portuguese, English and German" width="100%">
</p>

**Meaningful phrase generator — memorable sentences in Portuguese, English and German, with exact entropy.**  
Built entirely in Python for CLI environments on Linux and Windows.

[![Maintained](https://img.shields.io/badge/Maintained-Yes%202026-4fc08d?style=flat&logo=maintenance&logoColor=white)](https://github.com/gerivanc/xphrase)
[![CI](https://github.com/gerivanc/xphrase/actions/workflows/python-app.yml/badge.svg)](https://github.com/gerivanc/xphrase/actions/workflows/python-app.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=flat&logo=licenses)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue?style=flat&logo=python)](https://python.org)
[![PyPI](https://img.shields.io/badge/PyPI-xphrase-blue?style=flat&logo=pypi)](https://pypi.org/project/xphrase/)
[![TestPyPI](https://img.shields.io/badge/TestPyPI-xphrase-3700b3?style=flat&logo=pypi)](https://test.pypi.org/project/xphrase/)

--- 

## 📑 Table of Contents
- [🧠 Project Overview](#-project-overview)
- [📜 Disclaimer](#-disclaimer)
- [🌍 Interactive Web Version](#-interactive-web-version)
- [✨ Features](#-features)
- [📋 Requirements](#-requirements)
- [💾 Installation](#-installation)
- [📟 Command Line Interface](#-command-line-interface)
- [🔐 Generation Rules](#-generation-rules)
- [📚 Word Bank Specs](#-word-bank-specs)
- [📊 XPhrase Calculation Methodology](#-xphrase-calculation-methodology)
- [📢 Reporting Issues](#-reporting-issues)
- [🐞 Reporting Bugs](#-reporting-bugs)
- [🛡️ Security - Reporting a Vulnerability](#️-security---reporting-a-vulnerability)
- [🤝 Contributing](#-contributing)
- [📝 Release Notes](#-release-notes)
- [📅 Changelog](#-changelog)
- [💬 Contact](#-contact)
- [📄 License](#-license)

--- 

# 🧠 Project Overview
**XPhrase Generation v2.0.0** is a multilingual generator of **meaningful, memorable and grammatically correct phrases** in **Portuguese**, **English** and **German**, designed for command-line (CLI) usage and also available as a web page.

Instead of gluing random words together, XPhrase now builds real sentences from **semantic frames** and a small **rule-based grammar** for each language:

| 🇧🇷 Português | 🇬🇧 English | 🇩🇪 Deutsch |
|---|---|---|
| O conhecimento abre novas oportunidades. | Knowledge opens new opportunities. | Das Wissen öffnet neue Chancen. |
| A inteligência artificial vai transformar o mundo de maneira inevitável. | Artificial intelligence will transform the world in an inevitable way. | Die künstliche Intelligenz wird die Welt auf unvermeidliche Weise verändern. |
| Graças à internet, a distância já não é uma barreira. | Thanks to the internet, distance is no longer a barrier. | Dank des Internets ist die Entfernung keine Barriere mehr. |
| Toda grande descoberta começa com uma pergunta. | Every great discovery begins with a question. | Jede große Entdeckung beginnt mit einer Frage. |
| Sem esforço não há sucesso. | Without effort there is no success. | Ohne Fleiß gibt es keinen Erfolg. |

Every sentence is drawn with a **cryptographically secure RNG** (`secrets` in Python, `crypto.getRandomValues()` on the web) and its **entropy is computed exactly**, not estimated.

This project is:
- 💯 Written 100% in Python (standard library only)
- 🖥️ CLI-compatible for Linux and Windows
- 🌐 Mirrored in the web version by a JavaScript engine that produces **byte-identical** sentences (checked automatically in CI)

---

# 📜 Disclaimer
XPhrase phrases are made to be **remembered**: a natural sentence is a great motto, hint or low-stakes passphrase, and a sentence in **`xphrase` style** (≈ 80 bits) reaches master-password strength. Even so, the best practice is to keep your passwords in a reliable password manager, such as [Bitwarden©](https://bitwarden.com/), which I personally recommend, and to memorize only the master password of your vault. Enable two-factor authentication (2FA) whenever possible to enhance security. A great option for managing your 2FA is Ente Auth, a free, open-source, and cross-platform app that provides end-to-end encrypted backups. [Ente Auth](https://ente.io/auth/) ensures your 2FA codes are secure and synced across devices, with externally audited encryption, offering robust protection for all your accounts that support 2FA.

---

# 🌍 Interactive Web Version

Experience the XPhrase Generation directly in your browser! The web version offers all the functionality of the Python script in an intuitive and responsive interface.

### 🚀 Access the Web Version

<div align="center">
  
[**🌐 Try It Now on XPhrase Generation**](https://xphrase.gerivan.me/xphrase.html)

</div>

### ⚡ Interactive Demo

<div align="center">

[**📚 Interactive Readme**](https://xphrase.gerivan.me/)

</div>

### 📲 Install as an app (PWA)
The generator page (`xphrase.html`) is a **Progressive Web App**: on desktop or mobile a terminal-style card offers to install it (in Portuguese, English or German), with a live phrase preview. Once installed it opens in its own window and **works 100% offline** — the grammar engine runs in your browser, so no phrase ever leaves your device.

| Platform | How |
|---|---|
| Chrome, Edge, Opera, Brave, Samsung Internet | **INSTALL** button on the card or **⤓ INSTALL APP** in the header |
| iPhone / iPad (Safari) | Share **⬆︎** → **Add to Home Screen** |
| Safari on macOS | **File → Add to Dock** |

App shortcuts (right-click / long-press the icon) open the generator preset in Portuguese, English, German, the three languages side by side, or the 3-sentence master-password mode. The same presets work as links, e.g. `xphrase.html?lang=all` or `xphrase.html?style=xphrase&sentences=3&ascii=1`.

---

# ✨ Features
- 🗣️ **Meaningful sentences** in Portuguese, English and German — subject/verb/object agreement, adjective position, contractions (*do/da, ao/à*), German cases (*des Internets, zur Weisheit, keinen Erfolg*), V2 word order and separable verbs (*baut … auf*)
- 🧩 **18 semantic frames**: "X opens new doors", "X will transform the world", "Without X there is no Y", "Every great Z begins with W", "Thanks to X, people can…", and more
- 🔁 **Same idea in three languages** with `--translate`
- 🎲 **CSPRNG** (`secrets.SystemRandom` / `crypto.getRandomValues`) — no `random` module, no modulo bias
- 📐 **Exact entropy**: every sentence is equiprobable, so entropy = log₂(number of sentences); shown with crack-time estimates via `--entropy`
- 🔐 **Two styles**:
  - `natural` → `O conhecimento abre novas portas todos os dias.`
  - `xphrase` → `A4&música[4vai1~abrir2:possibilidades+1inesperadas7<sem3{fronteiraS` (the classic XPhrase look: a random symbol + digit between words, last letter uppercase)
- 🔤 `--ascii` transliterates accents (`ç→c`, `ä→ae`, `ß→ss`) for any keyboard layout
- 🌐 Web version with language/style selectors and a live entropy meter

---

# 📋 Requirements
- **Python 3.8+** — nothing else (standard library only, no `pip install` needed)
- **Git** to clone the repository
- Tested on:
  - ✅ Linux — Kali, Debian, Ubuntu, Parrot, Arch (including WSL)
  - ✅ macOS
  - ✅ Windows — PowerShell and CMD

Check your Python version:

```bash
python3 --version        # Linux / macOS
py --version             # Windows
```

---

# 💾 Installation
```bash
git clone https://github.com/gerivanc/xphrase.git
cd xphrase
python3 run.py
```

That's it — if a phrase appears, everything works:

```
A internet pode unir culturas sem fronteiras.
```

> 💡 **Always start commands with `python3 run.py`** (Windows: `py run.py` or `python run.py`), from inside the `xphrase` folder. It works right after cloning, with no permissions, virtual environments or extra packages.

> ⚠️ **PyPI:** `pip install xphrase` still installs the old **v1.0.4** (random words, different options). Until v2.0.0 is published there, use the repository as shown above.

---

# 📟 Command Line Interface

This section is a complete guide to generating phrases from the terminal: what each mode does, how to combine options, how to read the output and which configuration fits each purpose. Every output shown here comes from real runs. Phrases are random (cryptographically secure RNG), so yours will be different every time.

**In this section**
- [🚀 Quick start](#-quick-start)
- [🧭 Ways to launch XPhrase](#-ways-to-launch-xphrase)
- [⚙️ All options](#️-all-options)
- [🧬 Anatomy of a phrase](#-anatomy-of-a-phrase)
- [📚 Generation modes, one by one](#-generation-modes-one-by-one)
- [📋🔘 Interactive mode, step by step](#-interactive-mode-step-by-step)
- [📊 Reading the entropy report](#-reading-the-entropy-report)
- [🍳 Recipes: which command for which purpose](#-recipes-which-command-for-which-purpose)
- [🪟 Windows](#-windows)
- [❓ Troubleshooting](#-troubleshooting)

---

## 🚀 Quick start
Inside the project folder, these three commands show the three main ways of using XPhrase:

```bash
python3 run.py --lang en --count 5
python3 run.py --translate
python3 run.py --interactive
```

```
┌──(kaliuser㉿LENOVO-LOQ)-[~/xphrase]
└─$ python3 run.py --lang en --count 5
Education finds better paths every day.
Hope finds new connections over time.
Science can open countless possibilities every day.
Persistence creates new connections little by little.
Creativity can find unexpected paths over time.

└─$ python3 run.py --translate
PT  O conhecimento abre portas inesperadas pouco a pouco.
EN  Knowledge opens unexpected doors little by little.
DE  Das Wissen öffnet nach und nach unerwartete Türen.

└─$ python3 run.py --interactive
XPhrase Generation v2.0.0 - meaningful phrases in PT / EN / DE
============================================================

Options:
1. Generate a phrase
2. Generate multiple phrases
3. Same idea in Portuguese, English and German
4. Show combinatorial statistics
5. Exit

Enter your choice (1-5):
```

1. **Five English phrases**, one per line.
2. **One idea in three languages**: the same sentence realized in Portuguese, English and German, each with its own grammar (note the German word order: *nach und nach* comes before the object and the verb *öffnet* stays in second position).
3. **The interactive menu**, which asks questions instead of requiring options. See [Interactive mode, step by step](#-interactive-mode-step-by-step).

---

## 🧭 Ways to launch XPhrase
All launchers run exactly the same program and accept exactly the same options.

| Command | Works right after `git clone`? | Notes |
|---|---|---|
| `python3 run.py …` | ✅ Always | **Recommended.** No permissions or environment variables needed |
| `./run.py …` | After `chmod +x run.py` | Same as above, shorter to type |
| `./gerar …` | After `chmod +x gerar` | Portuguese alias of `run.py` |
| `./xphrase.sh …` | After `chmod +x xphrase.sh` | Bash launcher; works from any directory |
| `PYTHONPATH=src python3 src/xphrase/main.py …` | ✅ Always | Runs the module directly (developer style) |
| `py run.py …` | ✅ Windows | Use `python run.py …` if `py` is not available |

Enable the short launchers once (Linux / macOS / WSL):

```bash
./run.py --Interactive
```

Real example using four launchers in a row:

```
┌──(kaliuser㉿LENOVO-LOQ)-[~/xphrase]
└─$ ./run.py --interactive
XPhrase Generation v2.0.0 - meaningful phrases in PT / EN / DE
...
Enter your choice (1-5): 5
Goodbye!

└─$ PYTHONPATH=src python src/xphrase/main.py --lang en
Reading opens new doors over time.

└─$ ./xphrase.sh --translate
PT  O conhecimento abre oportunidades maravilhosas sem fronteiras.
EN  Knowledge opens wonderful opportunities without borders.
DE  Das Wissen öffnet ohne Grenzen wunderbare Chancen.

└─$ ./gerar --count 3
A tecnologia vai moldar o futuro de maneira inevitável.
O diálogo vai abrir novos caminhos sem fronteiras.
A inovação vai abrir melhores mundos com o tempo.
```

> On Kali, Debian and Ubuntu the `python` command may not exist; use `python3`. Without `chmod +x`, the `./` launchers answer `Permission denied`, but `python3 run.py` keeps working.

---

## ⚙️ All options

| Option | Short | Accepted values | Default | What it does |
|---|---|---|---|---|
| `--lang` | `-l` | `pt` `en` `de` `mix` | `pt` | Language of the phrase. `mix` draws a random language for each sentence |
| `--count` | `-n` | `1` to `20` | `1` | Number of phrases, one per line |
| `--sentences` | `-s` | `1` to `3` | `1` | Sentences joined in each phrase. Each one adds 16.75 bits |
| `--style` | — | `natural` `xphrase` | `natural` | `natural`: readable sentence. `xphrase`: words joined by random symbol + digit, last letter uppercase |
| `--ascii` | — | — | off | Replaces accented letters: `ç→c`, `ã→a`, `é→e`, `ä→ae`, `ö→oe`, `ü→ue`, `ß→ss` |
| `--translate` | `-t` | — | off | Prints the same idea in PT, EN and DE (combine with `--count` and `--ascii`) |
| `--entropy` | `-e` | — | off | Adds the exact entropy and crack-time estimates under each phrase |
| `--stats` | — | — | — | Prints the size of the sentence space and exits |
| `--interactive` | `-i` | — | — | Opens the question-based menu |
| `--version` | — | — | — | Prints `XPhrase Generation v2.0.0` |
| `--help` | `-h` | — | — | Prints the built-in help |

- Options can be written in any order and combined freely: `python3 run.py -l de -n 3 -s 2 -e`.
- Short and long forms are equivalent: `-n 5` = `--count 5`.
- Invalid values never generate a phrase; they print an error and exit (see [Troubleshooting](#-troubleshooting)).

---

## 🧬 Anatomy of a phrase
XPhrase does not glue random words. Every sentence is built from a **semantic frame**: a blueprint in which each slot is filled from a list of words that make sense together. The same choices are then written in each language with its own grammar.

```
O conhecimento │ vai   │ abrir │ portas │ inesperadas │ pouco a pouco.
Knowledge      │ will  │ open  │ unexpected doors     │ little by little.
Das Wissen     │ wird  │ nach und nach │ unerwartete Türen │ öffnen.
   subject       tense    verb    object + adjective     ending
```

| Slot | Example values | Grammar handled automatically |
|---|---|---|
| **Subject** | knowledge, curiosity, music, artificial intelligence, the internet, cryptography… | Article and gender: *o conhecimento*, *a música*, *das Wissen*, *die Musik* |
| **Tense** | present · future · "can" | *abre / vai abrir / pode abrir* · *opens / will open / can open* · *öffnet / wird … öffnen / kann … öffnen* |
| **Verb** | open, reveal, create, find, transform, connect, protect, build… | German separable verbs: *baut … auf* |
| **Adjective** (optional) | new, unexpected, countless, wonderful, infinite, better… | Agreement and position: *novas portas*, *portas inesperadas*, *neue Türen* |
| **Object** | doors, paths, horizons, the world, lives, our data, bridges… | Plural/singular, definite/indefinite (German word order depends on it) |
| **Ending** (optional) | every day, step by step, without borders, in an inevitable way… | Position in the sentence per language |

Besides "subject + verb + object", there are proverb-like families:

| Family | Portuguese | English | German |
|---|---|---|---|
| Key to | O esforço é a chave do sucesso. | Effort is the key to success. | Fleiß ist der Schlüssel zum Erfolg. |
| Without… | Sem curiosidade não há descoberta. | Without curiosity there is no discovery. | Ohne Neugier gibt es keine Entdeckung. |
| Where there is… | Onde há paciência, há sabedoria. | Where there is patience, there is wisdom. | Wo Geduld ist, ist auch Weisheit. |
| Every … begins | Toda grande descoberta começa com uma pergunta. | Every great discovery begins with a question. | Jede große Entdeckung beginnt mit einer Frage. |
| Thanks to… | Graças à internet, as pessoas podem aprender em qualquer lugar. | Thanks to the internet, people can learn anywhere. | Dank des Internets können Menschen überall lernen. |
| No longer a barrier | Graças à internet, a distância já não é uma barreira. | Thanks to the internet, distance is no longer a barrier. | Dank des Internets ist die Entfernung keine Barriere mehr. |

In total there are **18 frames** and **109,953 distinct sentences per language** (`python3 run.py --stats`).

---

## 📚 Generation modes, one by one

### 1️⃣ Single phrase (default)
**What it does:** one sentence in Portuguese, natural style.

```bash
python3 run.py
```
```
A internet pode unir culturas sem fronteiras.
```

**Use it for:** a quick motto, a writing prompt, a password hint. Alone it has 16.75 bits, so it is **not** a password (see [entropy](#-reading-the-entropy-report)).

---

### 2️⃣ Several phrases at once (`--count`)
**What it does:** generates 1 to 20 independent phrases, one per line, so you can pick the one you like best.

```bash
python3 run.py --lang en --count 5
```
```
Education finds better paths every day.
Hope finds new connections over time.
Science can open countless possibilities every day.
Persistence creates new connections little by little.
Creativity can find unexpected paths over time.
```

> 💡 Choosing your favorite from a list is convenient, but each pick you make by taste slightly reduces randomness. For passwords, use the first phrase generated.

---

### 3️⃣ Choosing the language (`--lang`)

| Value | Result |
|---|---|
| `pt` | Brazilian Portuguese (default) |
| `en` | English |
| `de` | German |
| `mix` | Each sentence in a random language (+1.58 bits per sentence) |

```bash
python3 run.py --lang de --count 3
```
```
Die künstliche Intelligenz kann ohne Grenzen wunderbare Chancen öffnen.
Die Freundlichkeit kann jeden Tag ferne Nationen vereinen.
Die Beharrlichkeit kann unendliche Türen öffnen.
```

```bash
python3 run.py --lang mix --count 3
```
```
Time can open better perspectives.
Courage can find new solutions in an inevitable way.
Music can reveal unexpected perspectives little by little.
```

With `mix`, languages are drawn independently, so the three phrases may come out in the same language, as above.

---

### 4️⃣ Same idea in three languages (`--translate`)
**What it does:** draws one sentence and writes it in Portuguese, English and German. Labels `PT`, `EN`, `DE` start each line.

```bash
python3 run.py --translate
```
```
PT  O conhecimento abre portas inesperadas pouco a pouco.
EN  Knowledge opens unexpected doors little by little.
DE  Das Wissen öffnet nach und nach unerwartete Türen.
```

With `--count`, each idea comes as a block of three lines, separated by a blank line:

```bash
python3 run.py --translate --count 2
```
```
PT  A matemática vai criar novas soluções todos os dias.
EN  Mathematics will create new solutions every day.
DE  Die Mathematik wird jeden Tag neue Lösungen schaffen.

PT  A imaginação revela oportunidades para todos.
EN  Imagination reveals opportunities for everyone.
DE  Die Fantasie zeigt für alle Chancen.
```

**Use it for:** studying languages, bilingual content, showing how the grammar adapts (gender, word order, verb position).
`--lang`, `--style` and `--sentences` are ignored in this mode; `--ascii` and `--count` work.

---

### 5️⃣ Longer phrases (`--sentences`)
**What it does:** joins 1, 2 or 3 independent sentences into a single phrase. Each extra sentence multiplies the number of possibilities by 109,953.

```bash
python3 run.py --lang pt --sentences 3 --entropy
```
```
O diálogo pode unir muitos corações além das palavras. A esperança vai revelar perspectivas passo a passo. A leitura vai criar caminhos maravilhosos.
  entropy : 50.2 bits (good)
  offline : 1.5 days to exhaust at 10 billion guesses/s
  online  : 42,122.8 years to exhaust at 1,000 guesses/s
```

| `--sentences` | Natural style | With `--lang mix` |
|---|---|---|
| 1 | 16.75 bits — weak | 18.33 bits — weak |
| 2 | 33.49 bits — fair | 36.66 bits — fair |
| 3 | 50.24 bits — good | 54.99 bits — good |

**Use it for:** a memorable passphrase that is easy to type on a phone (3 sentences).

---

### 6️⃣ Password style (`--style xphrase`)
**What it does:** turns the sentence into the classic XPhrase format. Step by step:

```
1. Natural sentence     A tecnologia pode abrir horizontes sem fronteiras.
2. Words (no . or ,)    A · tecnologia · pode · abrir · horizontes · sem · fronteiras
3. Random separator     between each pair of words: 1 symbol + 1 digit, in random order
                        symbols: ! @ # $ % ^ & * ( ) _ + - = [ ] { } | ; : , . < > ? ~ \
4. Last letter          converted to uppercase
5. Result               A1#tecnologia2~pode(9abrir;0horizontes6=sem7}fronteiraS
```

```bash
python3 run.py --style xphrase --entropy
```
```
A1#tecnologia2~pode(9abrir;0horizontes6=sem7}fronteiraS
  entropy : 71.5 bits (strong)
  offline : 10,745.6 years to exhaust at 10 billion guesses/s
  online  : 1.1e+11 years to exhaust at 1,000 guesses/s
```

Each separator has 2 × 28 × 10 = 560 possibilities (+9.13 bits), so strength depends on the number of words:

| Words in the sentence | Separators | Entropy |
|---|---|---|
| 5 | 4 | 53.3 bits — good |
| 6 | 5 | 62.4 bits — good |
| 7 | 6 | 71.5 bits — strong |
| 8 | 7 | 80.7 bits — excellent |
| 9 | 8 | 89.8 bits — excellent |
| 10 | 9 | 98.9 bits — excellent |

**How to memorize it:** remember the sentence (easy) and only the separators (6 to 9 short pairs). Better still: keep it in a password manager.

---

### 7️⃣ Keyboard-safe output (`--ascii`)
**What it does:** removes accents and umlauts, useful for systems or keyboards that reject them. Entropy does not change.

```bash
python3 run.py --lang de --count 2 --ascii
```
```
Die Beharrlichkeit wird Schritt fuer Schritt unendliche Tueren oeffnen.
Die Wissenschaft kann Schritt fuer Schritt neue Chancen zeigen.
```

| Original | `--ascii` |
|---|---|
| ä ö ü ß | ae oe ue ss |
| ç ã õ á é í ó ú â ê ô à | c a o a e i o u a e o a |

---

### 8️⃣ Maximum strength (3 sentences + xphrase + ascii)
```bash
python3 run.py --sentences 3 --style xphrase --ascii --entropy
```
```
A9^matematica0]pode7)abrir7!inumeras?7perspectivas4-todos_5os5^dias1,O}8respeito3$conecta<2coracoes!8distantes[2pelo<5mundo0<inteiro9>O4*esforco\3vai&0abrir<5possibilidades+0maravilhosas2=passo[3a5[passO
  entropy : 278.5 bits (excellent - master-password grade)
  offline : 2.1e+66 years to exhaust at 10 billion guesses/s
  online  : 2.1e+73 years to exhaust at 1,000 guesses/s
```

Far beyond what any attack can reach. Ideal for long-term encryption keys stored in a password manager. For a master password you type every day, one sentence in `xphrase` style (≈ 80 bits) is already excellent.

---

### 9️⃣ Statistics and version
```bash
python3 run.py --stats
```
```
XPhrase Generation v2.0.0 - combinatorial space
  frames              : 18
  distinct sentences  : 109,953 (identical count in PT, EN and DE)
  entropy / sentence  : 16.75 bits
  + mixed language    : +1.58 bits per sentence
  + xphrase separator : +9.13 bits per gap between words

  frame                  sentences
  open_paths                 44,352
  open_doors                  3,696
  create_solutions           29,568
  transform_world             5,472
  improve_lives               2,700
  connect_people             10,368
  nourish_soul                2,592
  protect_data                1,296
  build_bridges               8,250
  maxim_personal                126
  maxim_relational              189
  maxim_knowledge               168
  maxim_beauty                   60
  begins_with                   224
  thanks_connected              240
  thanks_growth                 320
  thanks_security               320
  no_barrier                     12
```

```bash
python3 run.py --version
```
```
XPhrase Generation v2.0.0
```

---

## 📋🔘 Interactive mode, step by step
```bash
python3 run.py --interactive
```

The menu is shown again after each action until you choose **5**:

| Option | What it does | Questions asked |
|---|---|---|
| **1** | Generates one phrase with its entropy report | Language → Style → Sentences |
| **2** | Generates a list of phrases, each with its entropy report | Language → Style → Sentences → How many |
| **3** | Draws one idea and shows it in PT, EN and DE | none |
| **4** | Shows the same statistics as `--stats` | none |
| **5** | Exits (`Ctrl+C` also exits) | none |

Each question shows the accepted values in `[ ]` and the default in `( )`:

| Question | Accepted answers | Default (press **Enter**) |
|---|---|---|
| `Language [pt/en/de/mix]` | `pt` `en` `de` `mix` | `pt` |
| `Style [natural/xphrase]` | `natural` `xphrase` | `natural` |
| `Sentences per phrase (1-3)` | `1` `2` `3` | `1` |
| `How many phrases (2-20)` | `2` … `20` (option 2 only) | `5` |

Invalid answers are rejected and the same question is repeated; nothing is generated with a wrong value.

**Real session.** Option 3 first, then option 2 with two typing mistakes (`6`), 3 sentences and 15 phrases, then exit:

```
Enter your choice (1-5): 3
  PT  A natureza vai melhorar o dia a dia todos os dias.
  EN  Nature will improve everyday life every day.
  DE  Die Natur wird unseren Alltag jeden Tag verbessern.

Options:
1. Generate a phrase
2. Generate multiple phrases
3. Same idea in Portuguese, English and German
4. Show combinatorial statistics
5. Exit

Enter your choice (1-5): 2
Language [pt/en/de/mix] (default pt): 6
  Please choose one of: pt, en, de, mix
Language [pt/en/de/mix] (default pt): pt
Style [natural/xphrase] (default natural): 6
  Please choose one of: natural, xphrase
Style [natural/xphrase] (default natural): natural
Sentences per phrase (1-3, default 1): 3
How many phrases (2-20, default 5): 15

1. O diálogo pode unir muitos corações além das palavras. A esperança vai revelar perspectivas passo a passo. A leitura vai criar caminhos maravilhosos.
  entropy : 50.2 bits (good)
  offline : 1.5 days to exhaust at 10 billion guesses/s
  online  : 42,122.8 years to exhaust at 1,000 guesses/s
2. O diálogo vai abrir horizontes maravilhosos sem fronteiras. A arte pode criar inúmeras soluções para todos. A inovação pode revelar novas oportunidades pouco a pouco.
  entropy : 50.2 bits (good)
  offline : 1.5 days to exhaust at 10 billion guesses/s
  online  : 42,122.8 years to exhaust at 1,000 guesses/s
3. A esperança pode criar inúmeros caminhos sem fronteiras. A persistência encontra conexões infinitas. O conhecimento vai criar soluções inesperadas pouco a pouco.
  entropy : 50.2 bits (good)
  offline : 1.5 days to exhaust at 10 billion guesses/s
  online  : 42,122.8 years to exhaust at 1,000 guesses/s
...
15. O diálogo abre portas infinitas passo a passo. A leitura abre mundos inesperados para todos. A internet conecta corações distantes sem fronteiras.
  entropy : 50.2 bits (good)
  offline : 1.5 days to exhaust at 10 billion guesses/s
  online  : 42,122.8 years to exhaust at 1,000 guesses/s

Options:
1. Generate a phrase
2. Generate multiple phrases
3. Same idea in Portuguese, English and German
4. Show combinatorial statistics
5. Exit

Enter your choice (1-5): 5
Goodbye!
```

Option **1**, accepting the defaults for style and sentences (just **Enter**):

```
Enter your choice (1-5): 1
Language [pt/en/de/mix] (default pt): en
Style [natural/xphrase] (default natural):
Sentences per phrase (1-3, default 1):
Generated phrase: Hope can open infinite perspectives over time.
  entropy : 16.7 bits (weak - memorable motto, not a password)
  offline : less than a second to exhaust at 10 billion guesses/s
  online  : 1.8 minutes to exhaust at 1,000 guesses/s
```

---

## 📊 Reading the entropy report
`--entropy` (and both generation options of the interactive menu) add three lines under each phrase:

```
  entropy : 50.2 bits (good)
  offline : 1.5 days to exhaust at 10 billion guesses/s
  online  : 42,122.8 years to exhaust at 1,000 guesses/s
```

| Line | Meaning |
|---|---|
| `entropy` | Exact number of bits: the phrase is one of 2<sup>bits</sup> equally likely possibilities. It is calculated from the generator, not estimated from the text |
| `offline` | Time to try **every** possibility if an attacker stole a fast password hash and uses GPUs (10¹⁰ guesses/s). On average, half of that time is enough |
| `online` | Same, against a login that limits attempts (10³ guesses/s) |

The calculation assumes the worst case: **the attacker knows XPhrase, its word lists and its rules**. Security comes only from the random choices.

| Label | Bits | Suitable for |
|---|---|---|
| weak | < 28 | Mottos, hints, writing prompts — never a password |
| fair | 28 – 49 | Only behind rate limiting / 2FA (e.g. a PIN-like unlock phrase) |
| good | 50 – 63 | Ordinary online accounts |
| strong | 64 – 79 | Important accounts, Wi-Fi |
| excellent | ≥ 80 | Master password of a password manager, disk encryption |

---

## 🍳 Recipes: which command for which purpose

| I want… | Command | Typical entropy |
|---|---|---|
| A motto or writing prompt | `python3 run.py` | 16.8 bits |
| 10 ideas to choose from, in English | `python3 run.py -l en -n 10` | 16.8 bits each |
| To practice languages | `python3 run.py --translate -n 5` | — |
| A memorable passphrase for an online account | `python3 run.py -s 3 -e` | 50.2 bits |
| A stronger memorable passphrase | `python3 run.py -l mix -s 3 -e` | 55.0 bits |
| A strong password for any keyboard | `python3 run.py --style xphrase --ascii -e` | 53 – 99 bits |
| A master password | `python3 run.py --style xphrase --ascii -e` and keep only results ≥ 80 bits | 80+ bits |
| An encryption key for a password manager | `python3 run.py -s 3 --style xphrase --ascii -e` | 240+ bits |

---

## 🪟 Windows
Same commands, replacing `python3` with `py` (or `python`), in PowerShell or CMD:

```powershell
git clone https://github.com/gerivanc/xphrase.git
cd xphrase
py run.py --lang en --count 5
py run.py --translate
py run.py --interactive
py run.py --style xphrase --ascii --entropy
```

> In old CMD windows, accented letters may display incorrectly. Use Windows Terminal, run `chcp 65001` first, or add `--ascii`.

---

## ❓ Troubleshooting

| Message | Cause | Fix |
|---|---|---|
| `Permission denied` | Launcher called as `./run.py` without execute permission | Use `python3 run.py …` or run `chmod +x run.py gerar xphrase.sh` once |
| `python: command not found` | Kali / Debian / Ubuntu only ship `python3` | Type `python3` (Windows: `py`) |
| `can't open file 'run.py'` | You are not inside the project folder | `cd xphrase` first |
| `No module named 'xphrase'` | Running `src/xphrase/main.py` without `PYTHONPATH=src` | Use `python3 run.py` |
| `Error: unknown language 'xx' (use pt, en, de or mix)` | Invalid `--lang` value | Use `pt`, `en`, `de` or `mix` |
| `Error: --count must be between 1 and 20` | Count out of range | `--count 1` … `--count 20` |
| `Error: --sentences must be between 1 and 3` | Too many sentences | `--sentences 1`, `2` or `3` |
| `error: argument --style: invalid choice` | Invalid style | `natural` or `xphrase` |
| `error: unrecognized arguments: --min 3` | Option from v1.0.4 | Removed in v2.0.0; use `--sentences` |
| `Please choose one of: …` (interactive mode) | Invalid answer to a question | Type one of the listed values or press **Enter** for the default |

---

# 🔐 Generation Rules
- A phrase has **1 to 3 sentences**; each sentence is chosen **uniformly** among all grammatical sentences of the 18 frames
- Inside a frame, **every combination is meaningful** — subjects, verbs and objects are grouped by meaning (what *opens doors*, what *connects people*, what *protects data*…)
- The same sentence index produces the **same idea** in PT, EN and DE
- `natural` style: capitalized sentence ending with a period
- `xphrase` style: words joined by a random **special character + digit** (either order) from `!@#$%^&*()_+-=[]{}|;:,.<>?~\` and `0–9`; the **last letter is uppercase**

---

# 📚 Word Bank Specs
The lexicons live in `src/xphrase/data/`, one file per language, all sharing the same concept IDs:

| File | Content |
|---|---|
| `portuguese_words.py` | nouns with article/gender, adjectives with 4 forms + position, verbs (3rd person + infinitive) |
| `english_words.py` | nouns, adjectives, verbs (3rd person + infinitive) |
| `german_words.py` | nouns with article + genitive, verbs with separable prefixes, accusative/dative phrases, definiteness for word order |
| `frames.py` | the 18 language-independent semantic frames |

After editing any lexicon, run `python3 tools/build_web_data.py` to regenerate `docs/xphrase-data.js`, and `python3 tools/check_web_parity.py` to confirm that the web and CLI engines agree.

---

# 📊 XPhrase Calculation Methodology
Each frame is a product of independent slots, so the number of sentences is exact:

```
TOTAL = Σ (frames) |subject| × |tense| × |verb| × |adjective| × |object| × |ending| …
      = 109,953 sentences per language   (run: python3 run.py --stats)
H(sentence)         = log2(109,953)           ≈ 16.75 bits
H(mix language)     = + log2(3)               ≈ +1.58 bits per sentence
H(xphrase gap)      = + log2(2 × 28 × 10)     ≈ +9.13 bits per gap between words
```

| Configuration | Entropy |
|---|---|
| 1 natural sentence | ≈ 16.8 bits — a motto, not a password |
| 3 natural sentences | ≈ 50.2 bits — good |
| 1 sentence, `xphrase` style (8 words) | ≈ 80.7 bits — excellent |
| 3 sentences, `xphrase` style | ≈ 240+ bits |

See the [XPHRASECALCULATION.md](https://github.com/gerivanc/xphrase/blob/main/XPHRASECALCULATION.md) for the full methodology.

---

# 📢 REPORTING ISSUES
Help us improve **XPhrase Generation** by reporting bugs or suggesting enhancements to project. 
To report a bug, suggest a feature, or ask a question:
1. Go to the [Issues tab](https://github.com/gerivanc/xphrase/issues).

2. Click **New issue**.

3. View the available options and select to: **Report Bug** and/or [**Report Issue**](https://github.com/gerivanc/xphrase/blob/main/.github/ISSUE_TEMPLATE/issue_template.md). For security vulnerabilities, please follow our [Security Policy](https://github.com/gerivanc/xphrase/blob/main/SECURITY.md).

---

# 🐞 REPORTING BUGS
If you encounter a bug in the **XPhrase Generation**, please report it using our dedicated [Bug Report template](https://github.com/gerivanc/xphrase/blob/main/.github/ISSUE_TEMPLATE/bug_report.md). This template ensures that your report includes essential details, such as steps to reproduce, environment information, and logs, enabling us to address issues efficiently. For other types of contributions or inquiries, refer to our [CONTRIBUTING.md](https://github.com/gerivanc/xphrase/blob/main/CONTRIBUTING.md).

---

# 🛡️ Security - Reporting a Vulnerability
For security vulnerabilities, follow the process in [SECURITY.md](https://github.com/gerivanc/xphrase/blob/main/SECURITY.md) instead of opening a public issue. We recommend using a password manager and enabling 2FA for enhanced security.

---

# 🤝 CONTRIBUTING
Contributions are welcome! Please follow the guidelines in [CONTRIBUTING.md](https://github.com/gerivanc/xphrase/blob/main/CONTRIBUTING.md).

---

# 📝 RELEASE NOTES
See the [RELEASE.md](https://github.com/gerivanc/xphrase/blob/main/RELEASE.md) for detailed release notes for each version.

---

# 📅 CHANGELOG
See the [CHANGELOG.md](https://github.com/gerivanc/xphrase/blob/main/CHANGELOG.md) for a detailed history of changes to this project.

---

# 💬 CONTACT
E-mail: ask@gerivan.me  
Location: Brazil  
Feel free to reach out for collaboration or feedback!

---

# 📜 LICENSE
This repository is licensed under the [MIT License](https://github.com/gerivanc/xphrase/blob/main/LICENSE.md).

---

#### Copyright © 2025-2026 Gerivan Costa dos Santos
**XPhrase Generation v2.0.0 — Meaningful phrases. Strong logic. Minimalist design © 2026**
