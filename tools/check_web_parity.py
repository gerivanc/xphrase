#!/usr/bin/env python3
"""
Check that the web engine (docs/xphrase-engine.js) and the Python engine
produce byte-identical sentences. Requires Node.js.

    python tools/check_web_parity.py
"""
import json
import os
import random
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "src"))

from xphrase import grammar  # noqa: E402

JS = """
require(%r); require(%r);
const indices = JSON.parse(process.argv[1]);
const out = {total: XPhrase.total, rows: indices.map(i => ['pt','en','de'].map(l => XPhrase.realize(i, l)))};
out.ascii = XPhrase.toAscii('Größer träumen, coração, ação');
process.stdout.write(JSON.stringify(out));
"""


def main():
    rng = random.Random(2026)
    indices = [0, grammar.TOTAL_SENTENCES - 1]
    offset = 0
    for size in grammar.FRAME_SIZES:          # first and last sentence of each frame
        indices += [offset, offset + size - 1]
        offset += size
    indices += [rng.randrange(grammar.TOTAL_SENTENCES) for _ in range(3000)]

    script = JS % (os.path.join(ROOT, "docs", "xphrase-data.js"),
                   os.path.join(ROOT, "docs", "xphrase-engine.js"))
    result = json.loads(subprocess.check_output(["node", "-e", script, json.dumps(indices)]))

    errors = 0
    if result["total"] != grammar.TOTAL_SENTENCES:
        print("total mismatch: js=%s py=%s" % (result["total"], grammar.TOTAL_SENTENCES))
        errors += 1
    if result["ascii"] != grammar.to_ascii("Größer träumen, coração, ação"):
        print("ascii mismatch: %r" % result["ascii"])
        errors += 1
    for index, row in zip(indices, result["rows"]):
        for lang, js_text in zip(["pt", "en", "de"], row):
            py_text = grammar.realize(index, lang)
            if js_text != py_text:
                errors += 1
                if errors < 10:
                    print("[%d/%s]\n  py: %s\n  js: %s" % (index, lang, py_text, js_text))
    if errors:
        print("FAILED: %d mismatches" % errors)
        sys.exit(1)
    print("OK: %d sentences x 3 languages identical in Python and JavaScript" % len(indices))


if __name__ == "__main__":
    main()
