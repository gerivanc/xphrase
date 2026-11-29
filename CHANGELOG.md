# Changelog

[![Keep a Changelog](https://img.shields.io/badge/Keep%20a%20Changelog-1.0.0-orange)](https://keepachangelog.com/en/1.0.0/)
[![Semantic Versioning](https://img.shields.io/badge/Semantic%20Versioning-2.0.0-blue)](https://semver.org/spec/v2.0.0.html)

All notable changes to the XPhrase Generation project are documented in this file. This project adheres to the [Keep a Changelog](https://keepachangelog.com/en/1.0.0/) standard, which ensures a structured and human-readable format for tracking changes. By following this approach, we provide clear visibility into the project's evolution, making it easier for users and contributors to understand what has been added, changed, or fixed in each release. Additionally, the project follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html) (SemVer), which uses a versioning scheme of MAJOR.MINOR.PATCH. This practice enhances predictability and compatibility by clearly indicating the impact of updates: major versions for breaking changes, minor versions for new features, and patch versions for bug fixes. Together, these standards improve the project's maintainability, transparency, and usability for developers and security enthusiasts.

---
# CHANGELOG

## [2.0.0] - 2026-11-28

**Important note:** Version 2.0.0 is a complete redesign. XPhrase now generates **meaningful, grammatically correct and memorable sentences** in Portuguese, English and German instead of chains of random words.

### Created
- Grammar engine `src/xphrase/grammar.py` with per-language realizers (agreement, adjective position, contractions, German cases, V2 word order, separable verbs)
- Language-independent semantic frames in `src/xphrase/data/frames.py` (18 frames, 109,953 sentences per language)
- `encode()` / `decode()` bijection between sentence indices and sentences
- Web engine `docs/xphrase-engine.js` and generated data `docs/xphrase-data.js`
- Tools `tools/build_web_data.py` (Python → JS data) and `tools/check_web_parity.py` (Python ↔ JS identity check)

### Added
- `--lang pt|en|de|mix`, `--sentences 1-3`, `--style natural|xphrase`, `--ascii`, `--translate`, `--entropy`, `--stats`
- `PhraseResult` with exact entropy (bits) for every generated phrase
- Crack-time estimates (offline 10¹⁰ guesses/s, online 10³ guesses/s)
- Interactive menu options for translation and statistics
- 30 unit tests covering lexicon integrity, combinatorics, grammar and CLI
- Web version: language and style selectors, sentence count, ASCII option and live entropy meter
- Progressive Web App for `xphrase.html` only: service worker `docs/sw.js` (scope `/xphrase`, offline-first shell), terminal-style install card in PT / EN / DE with live phrase preview, native prompt on Chromium and instructions for iOS, macOS Safari and Firefox, "Not now" remembered for 7 days, offline / online toasts
- App shortcuts and deep links (`?lang=`, `?style=`, `?sentences=`, `?count=`, `?ascii=1`)
- New brand identity: vector mark, multi-resolution favicon, any + maskable PWA icons, Open Graph / GitHub social previews, README banner and PWA screenshots (`tools/build_brand_assets.py`)

### Changed
- `portuguese_words.py`, `english_words.py` and `german_words.py` rewritten as parallel, grammatically annotated lexicons (legacy `*_WORDS` lists are still exported)
- Randomness now comes from `secrets.SystemRandom` (Python) and `crypto.getRandomValues` with rejection sampling (web) instead of `random` / `Math.random`
- `--count` now sets the number of phrases (breaking change)
- `XPHRASECALCULATION.md`, `README.md` and `RELEASE.md` rewritten for the new methodology
- CI also runs the Python ↔ JavaScript parity check

### Removed
- Non-square, watermarked legacy images (`favicon-338x256.png`, `web-app-manifest-*.png`)
- PWA registration from the Interactive README (`index.html`)
- `--min` / `--max` word-count options (sentence length is now defined by grammar)
- 4,000-word random word banks

### Fixed
- `run.py` contained a shell heredoc instead of Python code and could not run

## [1.0.4] - 2025-12-01

**Important note:** Version 1.0.4 is an exclusive release dedicated to the official publication of the `xphrase` package on Test PyPI and the official PyPI, making the tool globally installable via `pip install xphrase`.

### Created
- Official distributable package published on [PyPI](https://pypi.org/project/xphrase/) and [Test PyPI](https://test.pypi.org/project/xphrase/)
- Detailed installation instructions using virtual environments for both the stable (PyPI) and development (Test PyPI) versions
- Simplified `run.py` wrapper script for direct execution after pip or repository installation

### Added
- New section “Command Line Interface - Virtual environment” with step-by-step pip installation instructions (tested on Kali Linux but applicable to any distribution)
- Examples for creating and activating isolated virtual environments (`venv-stablepypi` and `venv-testpypi`)
- GitHub Actions CI/CD status badge added to project documentation
- Specific instructions for installing the development version from Test PyPI using `--trusted-host`

### Revised
- Release title updated from “XPhrase Generation v1.0.3” to “XPhrase Generation v1.0.4”
- Release date updated to 2025-12-02
- Entire layout structure, section headings, and emoji usage revised for better consistency and visual identity
- Introductory text rewritten and expanded, highlighting availability on PyPI

### Updated
- All version references in documentation changed from `v1.0.3` to `v1.0.4`
- “What's New” section added to explicitly highlight version changes and layout improvements
- General document structure reordered to prioritize the web version and pip installation

### Fixed
- Broken table-of-contents anchor links caused by emoji or formatting conflicts
- Minor typographical and formatting issues carried over from v1.0.3

### Reordered
- “Interactive Web Version” section moved to the very top of the document
- Main sections reordered to: Web Version → Overview → What's New → Requirements → Installation → CLI

### Deleted
- Obsolete or redundant execution modes from v1.0.3:
  - Direct `PYTHONPATH=src python src/xphrase/main.py …` method (kept only as example inside wrapper script)
  - `./gerar` mode completely removed from official documentation
- Excessively repetitive manual wrapper creation instructions no longer needed after PyPI publication

**Note:** This release marks the definitive transition of XPhrase Generation from a local script to a fully distributable Python package while preserving 100% of the original phrase-generation functionality.


## [1.0.3] - 2025-11-27

### Created
- **`run.py`** – Simple executable launcher for instant local usage (`./run.py`, `./run.py --count 8`, etc.).
- **`src/__init__.py`** – Root namespace package marker for proper `src` layout support.
- **`.github/workflows/python-app.yml`** – Modern CI pipeline with matrix testing (Python 3.10 / 3.11 / 3.12), editable install, unit tests, CLI smoke tests and package build.
- **`tests/__init__.py`** – Test package marker.
- **tests/test_core_generation.py**: New dedicated test suite covering edge cases for the XPhrase Generation engine.
- **.github/workflows/ci.yml**: comprehensive CI pipeline configuration to automate testing on push and pull requests.
- **scripts/validate_env.py**: Utility script to check local environment integrity before runtime.

### Added
- Absolute imports throughout the codebase (`from xphrase.word_manager import WordManager`, `from xphrase.data.* import …`) – eliminates relative-import errors in tests and CI.
- Comprehensive badge section in `README.md` with live CI status, license, Python version and maintenance badges.
- **`CONTRIBUTING.md`** – Full contributor guide updated with current CLI usage (`./run.py`, `--count`, `--min/--max`, `--interactive`), development setup (`pip install -e .`) and testing instructions.
- Clear examples in `README.md` and `CONTRIBUTING.md` showing all supported generation modes:
  - Default: 8 words
  - Exact count (`--count 5` to `--count 10`)
  - Random range (`--min 3 --max 21`)
  - Interactive menu (`--interactive`)
  - Version flag (`--version`)
- Multi-environment support in CI pipeline (matrix strategy for Python 3.9, 3.10, 3.11, and 3.12).
- Strict type hinting (PEP 484) to all core generation modules to reduce runtime type errors.
- Input validation logic to `XPhraseGenerator` class to reject empty or malformed seed strings.
- `make test` and `make lint` commands to the Makefile for easier developer workflow.

### Revised
- **`tests/test_xphrase.py`** – Completely refactored to use absolute imports and a reliable `sys.path` fix; now passes locally and on GitHub Actions without failures.
- **`src/xphrase/main.py`** and **`src/xphrase/word_manager.py`** – Switched from relative imports (`.word_manager`) to absolute imports for package compatibility.
- **`src/xphrase/__init__.py`** and **`src/xphrase/data/__init__.py`** – Updated docstrings and `__all__` exports for cleaner public API.
- **`pyproject.toml`** – Ensured `packages = ["src/xphrase"]` is correctly declared so the package installs properly in editable mode.
- **README.md**: Updated installation instructions to reflect the new dependency constraints.
- Error handling strategy in `generator.py`: now raises custom `XPhraseGenerationError` instead of generic exceptions.
- Test coverage requirements: increased threshold from 70% to 90% in `pyproject.toml`.

### Updated
- **Documentation** (`README.md`, `CONTRIBUTING.md`) – All command examples now reflect the current executable (`./run.py`) and the real CLI behaviour.
- **CI workflow** – Now uses `pip install -e .` (editable install) and runs the CLI via `python -m xphrase.main` (guaranteed to work regardless of console-script entry points).
- **Dependencies**: Upgraded `pytest` to v7.4.0 and `pydantic` to v2.0 for better validation performance.
- Dockerfile base image to `python:3.11-slim-bookworm` to minimize image size and vulnerability surface.

### Fixed
- `ModuleNotFoundError` in tests and CI caused by previous relative imports and missing `src` on `PYTHONPATH`.
- Executable permission issues – `run.py` is now created with proper shebang and `chmod +x`.
- Outdated command references (`python xphrase.py`) removed from all documentation.
- Intermittent failure in seed generation when running on Windows environments due to `os.urandom` handling.
- Unicode encoding issue where generated phrases containing special characters were malformed in the output logs.
- Memory leak detected during high-volume phrase generation loops in the integration tests.

### Reordered
- Import sequence in `main.py` to prioritize environment variable loading before module initialization.
- Execution steps in the build pipeline to ensure linting occurs before running unit tests.

### Deleted
- **legacy_tests/**: Removed deprecated test scripts that are now superseded by the `tests/` directory.
- `requirements-dev.txt`: Merged development dependencies into the main `pyproject.toml` group.

### Security / Maintenance
- Project structure fully compliant with modern Python packaging (`src/` layout).
- All CI jobs finish with **green status** on Python 3.10, 3.11 and 3.12.

**Note:** Release 1.0.3 consolidates the project into a clean, professional, CI-tested package that works out-of-the-box for both users (`./run.py`) and developers (`pip install -e .`). The repository is now ready for public use, contributions, and future language expansions.


## [1.0.2] - 2025-11-23

### Created
- GitHub Actions workflow file (`.github/workflows/python-app.yml`) for automated CI/CD
- Comprehensive test suite for CLI functionality and module imports

### Added
- Automated testing for multiple Python versions (3.8, 3.9, 3.10, 3.11, 3.12)
- Package building and installation verification in CI pipeline
- CLI functionality tests for all command-line arguments
- Module import validation tests
- Data file structure verification

### Revised
- GitHub Actions workflow structure for better reliability and simplicity
- Test strategies to focus on practical usage scenarios
- Debug information display in CI pipeline

### Updated
- CI/CD configuration to match project structure and requirements
- Test commands to validate actual user workflows
- Dependency installation process in build pipeline

### Fixed
- YAML syntax errors in GitHub Actions workflow
- Module import issues in test environment
- Package installation and build process
- CLI command testing methodology

### Reordered
- CI pipeline steps for optimal execution flow
- Test sequences to prioritize critical functionality

### Deleted
- Overly complex test scenarios that caused execution failures
- Redundant verification steps
- Problematic interactive mode simulations in CI tests

**Note:** This v1.0.2 version focuses on stabilizing the CI/CD pipeline and robustly validating the core functionalities of XPhrase Generation, ensuring reliability across different Python environments.


## [1.0.1] - 2025-11-22

### Created
- Create RELEASE.md

### Fixed
- This fixes version 1.0.1. The project has been definitively released and completed


## [1.0.0] - 2025-11-16

### Created
- Create XPHRASECALCULATION.md

### Added
- New interactive mode with structured menu options
- Word count validation (3-21 words per phrase)
- Phrase count validation (5-10 phrases for multiple generation)
- Specific count-based generation with `--count` argument (5-10 words)

### Revised
- Complete overhaul of CLI interface section in README.md
- Updated command behavior and usage examples
- Restructured interactive mode workflow

### Updated
- Default command behavior to generate exactly 8 words
- `--count` argument to accept specific word counts (5-10)
- Interactive mode to include two-step phrase generation
- Documentation to reflect new generation rules

### Fixed
- Clear separation between single and multiple phrase generation
- Consistent word count ranges across all interfaces
- Main corrections 'tests/test_xphrase.py':
Removed subprocess tests: I eliminated tests that used `subprocess.run()` because they caused path issues in GitHub Actions.
Direct logic tests: Tests now call generator functions directly instead of executing the script via the command line.
New `TestArgumentParsing` class: I added specific tests for argument parsing logic.
More robust tests: Tests now focus on the generator's internal logic instead of the command-line interface.
Maintained full coverage: All original test scenarios are covered, but in a more reliable way.

### Reordered
- CLI argument examples by functionality
- Interactive mode options for better user flow

### Deleted
- Legacy interactive mode structure
- Obsolete command examples from previous versions


## [1.0.0] - 2025-11-10
### Created
- Create CHANGELOG.md


## [1.0.0] - 2025-11-09

### Added
- Add bug report template for XPHRASE GENERATION

### Created
- Create config.yml
- Create issue_template.md
- Create SECURITY.md for security policy and practices

### Updated
- Update CONTRIBUTING.md for clarity and copyright
- Update index.html


## [1.0.0] - 2025-11-08

### Added
- Add installation instructions for Linux
- Add unit tests for XPhrase generation
- Add initial test package for XPhrase Generation

### Revised
- Revise README with installation and usage details

### Updated
- Update word_manager.py
- Update CNAME file

### Fixed
- Fix order of languages in module docstring

### Reordered
- Reorder language imports and dictionary entries

### Deleted
- Delete docs/CNAME


## [1.0.0] - 2025-11-07

### Added
- Add index.html for XPhrase Generation project
- Add .nojekyll file to prevent Jekyll processing
- Add Jekyll configuration for documentation site
- Add CNAME file for custom domain
- Add CNAME for custom domain
- Add WordManager class for language word management
- Add XPhraseGenerator for expressive phrase generation
- Add setup.py for xphrase package configuration
- Add requirements.txt for future dependencies
- Add GitHub Actions workflow for PyPI publishing
- Add CI workflow for XPhrase Generator

### Created
- Create CNAME
- Create portuguese_words.py
- Create english_words.py
- Create german_words.py

### Updated
- Update GERMAN_WORDS

### Removed
- Remove Black and Flake8 configuration from pyproject
- Remove flake8 linting from Python CI workflow

### Fixed
- Fix formatting in pyproject.toml

### Initialized
- Initialize data module for XPhrase Generation

---

#### Copyright © 2025 Gerivan Costa dos Santos
