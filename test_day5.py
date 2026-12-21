import io
import itertools
import os
from contextlib import nullcontext, redirect_stdout

SILENCE_OUTPUT = True  # set to False to see your debug prints

GREEN = "\033[92m"
RED = "\033[91m"
RESET = "\033[0m"

os.system("")  # enables colour codes in older Windows consoles


def silenced():
    return redirect_stdout(io.StringIO()) if SILENCE_OUTPUT else nullcontext()


# day5.py runs its whole script on import, so silence that too
with silenced():
    from day5 import pressButtonResult

BUTTONS = ["9", "*9", "/2", "1->9", "oct", "bksp"]
MAX_PRESSES = 3

EXAMPLES = [
    ([], 0),
    (["9", "oct", "bksp"], 1),
    (["9", "/2", "/2"], 2),
    (["9", "/2"], 4),
    (["9", "oct", "/2"], 5),
    (["9", "*9", "bksp"], 8),
    (["9"], 9),
    (["9", "oct"], 11),
    (["9", "oct", "oct"], 13),
    (["9", "/2", "*9"], 36),
    (["9", "*9", "/2"], 40),
    (["9", "9", "/2"], 49),
    (["9", "*9"], 81),
    (["9", "*9", "1->9"], 89),
    (["9", "9"], 99),
    (["9", "oct", "9"], 119),
    (["9", "*9", "oct"], 121),
    (["9", "9", "oct"], 143),
    (["9", "*9", "*9"], 729),
    (["9", "*9", "9"], 819),
    (["9", "9", "*9"], 891),
    (["9", "9", "9"], 999),
]
EXPECTED_SUM = 4268


def run(sequence):
    value = "0"
    with silenced():
        for instruction in sequence:
            value = pressButtonResult(instruction, value)
    return int(value)


def label(sequence):
    return "".join(f"[{b}]" for b in sequence) or "(no buttons)"


WIDTH = max(len(label(s)) for s, _ in EXAMPLES) + 2


def row(name, expected, actual):
    ok = actual == expected
    colour = GREEN if ok else RED
    print(f"{colour}{name:<{WIDTH}} {expected:>8} {actual:>8}  {'PASS' if ok else 'FAIL'}{RESET}")
    return ok


print(f"{'SEQUENCE':<{WIDTH}} {'EXPECTED':>8} {'ACTUAL':>8}  RESULT")
passed = 0
for sequence, expected in EXAMPLES:
    passed += row(label(sequence), expected, run(sequence))

# Sum of every distinct number reachable in up to MAX_PRESSES presses
# (buttons can be pressed more than once, e.g. [9][9][9])
reachable = set()
for presses in range(MAX_PRESSES + 1):
    for sequence in itertools.product(BUTTONS, repeat=presses):
        reachable.add(run(sequence))

sum_ok = row("SUM (distinct)", EXPECTED_SUM, sum(reachable))
passed += sum_ok

total_tests = len(EXAMPLES) + 1
colour = GREEN if passed == total_tests else RED
print(f"\n{colour}{passed}/{total_tests} passed{RESET}")