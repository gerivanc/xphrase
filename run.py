#!/usr/bin/env python3
"""Run XPhrase Generation straight from the repository: ./run.py --help"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))

from xphrase.main import main  # noqa: E402

if __name__ == "__main__":
    main()
