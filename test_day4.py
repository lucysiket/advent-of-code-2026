import io
import os
from contextlib import nullcontext, redirect_stdout

from day4 import getShortestSequenceLength

SILENCE_OUTPUT = True  # set to False to see your debug prints

GREEN = "\033[92m"
RED = "\033[91m"
RESET = "\033[0m"

os.system("")  # enables colour codes in older Windows consoles

EXAMPLES = [
    ("rgbrgbrgbr", 3),
    ("?rv", 2),
    ("o??v???y", 5),
    ("??bg?v??", 4),
    ("??b?????", 1),
    ("???", 1),
    ("rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r", 16),
]

WIDTH = max(len(b) for b, _ in EXAMPLES) + 2


def run(barcode):
    with redirect_stdout(io.StringIO()) if SILENCE_OUTPUT else nullcontext():
        return getShortestSequenceLength(barcode)


def row(name, expected, actual):
    ok = actual == expected
    colour = GREEN if ok else RED
    print(f"{colour}{name:<{WIDTH}} {expected:>8} {actual:>8}  {'PASS' if ok else 'FAIL'}{RESET}")
    return ok


print(f"{'BARCODE':<{WIDTH}} {'EXPECTED':>8} {'ACTUAL':>8}  RESULT")
passed = 0
total = 0
for barcode, expected in EXAMPLES:
    actual = run(barcode)
    total += actual
    passed += row(barcode, expected, actual)

row("TOTAL", sum(e for _, e in EXAMPLES), total)

colour = GREEN if passed == len(EXAMPLES) else RED
print(f"\n{colour}{passed}/{len(EXAMPLES)} passed{RESET}")