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
- Python 3.8+
- No external dependencies
- Works on:
  - ✅ Linux (Debian, Ubuntu, Arch, etc.)
  - ✅ Windows (PowerShell, CMD)

---

# 💾 Installation
1. No additional dependencies are required, as the project uses only Python standard libraries.
2. Ensure you have Python 3.8 or higher installed.
3. Clone the repository:

```
git clone https://github.com/gerivanc/xphrase.git
cd xphrase
```

---

# 📟 Command Line Interface
After installation, open the repository folder and use any of the launchers below (`./run.py`, `./gerar`, `./xphrase.sh` or `PYTHONPATH=src python src/xphrase/main.py`). If you installed with `pip install xphrase`, just type `xphrase`.

| Option | Description |
|---|---|
| `-l, --lang pt\|en\|de\|mix` | Language (default `pt`); `mix` picks a random language per sentence |
| `-n, --count N` | Number of phrases (1–20) |
| `-s, --sentences N` | Sentences per phrase (1–3) — more sentences, more entropy |
| `--style natural\|xphrase` | Readable sentence, or words joined by random symbol+digit pairs |
| `--ascii` | Remove accents and umlauts |
| `-t, --translate` | Show the same sentence in PT, EN and DE |
| `-e, --entropy` | Print the exact entropy and crack-time estimates |
| `--stats` | Print the size of the sentence space per frame |
| `-i, --interactive` | Interactive menu |
| `--version` | Show the version |

### 📏✨ One phrase in Portuguese (default)
```
./run.py
A leitura alimenta a alma todos os dias.
```

### 🇬🇧 Five phrases in English
```
./run.py --lang en --count 5
```

### 🇩🇪 Two German sentences in one passphrase, with entropy
```
./run.py --lang de --sentences 2 --entropy
Die Musik verbindet ohne Grenzen ferne Kulturen. Ohne Neugier gibt es keine Entdeckung.
  entropy : 33.5 bits (fair - only behind rate limiting / 2FA)
  offline : 1.2 seconds to exhaust at 10 billion guesses/s
  online  : 139.9 days to exhaust at 1,000 guesses/s
```

### 🔐 Master-password grade (3 sentences, XPhrase style, ASCII)
```
./run.py --sentences 3 --style xphrase --ascii --entropy
```

### 🔁 The same idea in three languages
```
./run.py --translate
PT  Graças à criptografia, as empresas podem compartilhar segredos com segurança.
EN  Thanks to cryptography, companies can share secrets safely.
DE  Dank der Kryptografie können Unternehmen sicher Geheimnisse teilen.
```

### 📋🔘 Interactive menu
```
./run.py --interactive
```

### 🧪 Other launchers
```
PYTHONPATH=src python src/xphrase/main.py --lang en
./xphrase.sh --translate
./gerar --count 3
```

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

After editing any lexicon, run `python tools/build_web_data.py` to regenerate `docs/xphrase-data.js`, and `python tools/check_web_parity.py` to confirm that the web and CLI engines agree.

---

# 📊 XPhrase Calculation Methodology
Each frame is a product of independent slots, so the number of sentences is exact:

```
TOTAL = Σ (frames) |subject| × |tense| × |verb| × |adjective| × |object| × |ending| …
      = 109,953 sentences per language   (run: ./run.py --stats)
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
