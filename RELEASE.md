# XPhrase Generation v2.0.0

**Release Date:** November 29th, 2026

Released on 	2025/11/22 	

Last updated 	2026/11/29

Publisher 	[gerivanc](https://github.com/gerivanc/)

Changelog [Changelog](https://github.com/gerivanc/xphrase/blob/main/CHANGELOG.md)

Release Notes [RELEASE.md](https://github.com/gerivanc/xphrase/blob/main/RELEASE.md)

Reporting Issues	[Report a](https://github.com/gerivanc/xphrase/issues/new/choose)

---

# 🌍 Interactive Web Version

Experience the XPhrase Generation directly in your browser! The web version uses the same grammar engine as the Python CLI and produces exactly the same sentences.

<div align="center">
  
[**🌐 Try It Now on XPhrase Generation**](https://xphrase.gerivan.me/xphrase.html)

[**📚 Interactive Readme**](https://xphrase.gerivan.me/)

</div>

---

# 📋 Overview
**XPhrase Generation v2.0.0** is a complete redesign: phrases are no longer chains of random words but **meaningful, grammatically correct and memorable sentences** in **Portuguese**, **English** and **German**:

```
O conhecimento abre novas oportunidades.
Artificial intelligence will transform the world in an inevitable way.
Dank des Internets ist die Entfernung keine Barriere mehr.
```

# ✨ What's New
- 🗣️ **Grammar engine** (`src/xphrase/grammar.py`): gender/number agreement, adjective position, Portuguese contractions, German cases, V2 word order and separable verbs.
- 🧩 **18 semantic frames** guarantee that every generated sentence makes sense.
- 📚 **New lexicons**: `portuguese_words.py`, `english_words.py` and `german_words.py` rewritten as parallel, grammatically annotated dictionaries; `frames.py` added.
- 🔁 **`--translate`**: the same idea in PT, EN and DE.
- 🎲 **Cryptographically secure randomness** (`secrets`) replaces the `random` module.
- 📐 **Exact entropy** with `--entropy` and `--stats`; uniform sampling over 109,953 sentences per language.
- 🔐 **Two styles**: `natural` and `xphrase` (classic symbol+digit separators, ≈ 80 bits for one sentence).
- 🔤 **`--ascii`** transliteration for any keyboard.
- 🌐 **Web version rewritten** with language/style selectors and a live entropy meter; page size reduced from 160 KB to 39 KB.
- ✅ **30 unit tests** plus a Python ↔ JavaScript parity check in CI.

> ⚠️ **Breaking change:** `--count` now means *number of phrases*; `--min`/`--max` (word counts) were removed because sentence length is defined by grammar. Use `--sentences 1-3` to control length and entropy.

This project is:
- 💯 Written 100% in Python (standard library only)
- 🖥️ CLI-compatible for Linux and Windows
- 🌐 Mirrored in the browser by a JavaScript engine with identical output

## 📋 Requirements

- Python 3.8+
- No external dependencies
- Works on:
  - ✅ Linux (Debian, Ubuntu, Arch, etc.)
  - ✅ Windows (PowerShell, CMD)

---

# 💾 Installation

```
git clone https://github.com/gerivanc/xphrase.git
cd xphrase
./run.py
```

## 📦 Stable Version Installation (PyPI)

```bash
python3 -m venv venv-stablepypi
source venv-stablepypi/bin/activate
python -m ensurepip --upgrade
pip install --upgrade pip
pip install xphrase
xphrase --translate
```

## 🧪 Development Version Installation (Test PyPI)

```bash
python3 -m venv venv-testpypi
source venv-testpypi/bin/activate
python -m ensurepip --upgrade
pip install --upgrade pip
pip install -i https://test.pypi.org/simple/ --trusted-host test.pypi.org xphrase
xphrase --lang de --entropy
```

---

# 📟 Command Line Interface

```
./run.py                                   # 1 phrase in Portuguese
./run.py --lang en --count 5               # 5 phrases in English
./run.py --lang de --sentences 2 -e        # 2 German sentences + entropy
./run.py --lang mix --sentences 3          # 3 sentences, random language each
./run.py --style xphrase --ascii -e        # classic XPhrase look, ASCII only
./run.py --translate                       # same idea in PT, EN and DE
./run.py --stats                           # size of the sentence space
./run.py --interactive                     # menu
./run.py --version
```

The same options work with `./gerar`, `./xphrase.sh` and `PYTHONPATH=src python src/xphrase/main.py`.

### 🎮 Description of the interactive mode
#### XPhrase Generation v2.0.0 - meaningful phrases in PT / EN / DE
==================================================

1. **Generate a phrase** — asks for language, style and sentences per phrase; prints the phrase and its entropy
2. **Generate multiple phrases** — same questions plus how many phrases (2–20)
3. **Same idea in Portuguese, English and German**
4. **Show combinatorial statistics**
5. **Exit**

---

# 📬 Feedback
Help us improve by reporting issues using our [issue template](https://github.com/gerivanc/xphrase/blob/main/.github/ISSUE_TEMPLATE/issue_template.md).

Thank you for supporting **XPhrase Generation**! 🚀🔑
---
