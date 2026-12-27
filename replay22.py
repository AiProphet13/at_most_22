"""Replays register programs for the 60-bit puzzle, written from the puzzle's rules (not from any other program):
six registers, register 0 holds 3, register 1 holds 5, the others are empty; one instruction  k := i op j  with
op in + - * /; every result a whole number from 1 to 10^18, a division exact; all seven targets must appear.

  python replay22.py          the two listings of the 22-instruction program, the known 23 as a control,
                              and broken copies that must fail
"""
import sys

sys.stdout.reconfigure(encoding="utf-8")
LIM = 10**18
TARGETS = [1000000007, 1000000012, 2000000014, 1000000000039, 1000000000044, 2**58 - 1, 2**58 + 2]


def replay(prog, show=False):
    r = [3, 5, None, None, None, None]
    made = []
    for n, (op, i, j, k) in enumerate(prog, 1):
        a, b = r[i], r[j]
        if a is None or b is None:
            return False, "step %d reads an empty register" % n
        if op == "+":
            v = a + b
        elif op == "-":
            v = a - b
        elif op == "*":
            v = a * b
        elif op == "/":
            if b == 0 or a % b:
                return False, "step %d: division not exact" % n
            v = a // b
        else:
            return False, "step %d: unknown operation" % n
        if not 1 <= v <= LIM:
            return False, "step %d: result %d out of range" % (n, v)
        r[k] = v
        made.append(v)
        if show:
            print("  %2d  R%d = R%d %s R%d = %d%s" % (n, k, i, op, j, v, "   TARGET" if v in TARGETS else ""))
    missing = [t for t in TARGETS if t not in made]
    if missing:
        return False, "missing targets %s" % missing
    return True, "%d instructions, all 7 targets, largest value %d" % (len(prog), max(made))


A = [("+", 0, 1, 2), ("*", 0, 2, 3), ("+", 3, 2, 4), ("*", 4, 4, 5), ("-", 5, 3, 3), ("*", 5, 2, 5), ("*", 5, 5, 5),
     ("*", 5, 2, 5), ("*", 5, 5, 5), ("-", 1, 0, 2), ("+", 5, 2, 5), ("-", 5, 0, 5), ("+", 1, 2, 0), ("+", 4, 0, 4),
     ("*", 3, 3, 2), ("*", 2, 3, 5), ("*", 2, 2, 2), ("+", 5, 0, 5), ("+", 5, 1, 3), ("+", 5, 5, 5), ("+", 2, 4, 2),
     ("+", 2, 1, 2)]
B = [("+", 0, 1, 2), ("*", 0, 2, 3), ("+", 3, 2, 4), ("*", 4, 4, 5), ("-", 5, 3, 3), ("*", 5, 2, 5), ("*", 5, 5, 5),
     ("*", 5, 2, 5), ("*", 5, 5, 5), ("-", 1, 0, 2), ("+", 5, 2, 5), ("-", 5, 0, 5), ("+", 1, 2, 0), ("+", 4, 0, 4),
     ("*", 3, 3, 5), ("*", 5, 3, 3), ("+", 3, 0, 3), ("+", 3, 1, 0), ("+", 3, 3, 3), ("*", 5, 5, 5), ("+", 5, 4, 5),
     ("+", 5, 1, 5)]
KNOWN = [("+", 1, 0, 2), ("*", 2, 2, 3), ("+", 3, 3, 4), ("*", 4, 4, 4), ("*", 4, 4, 4), ("+", 4, 4, 4), ("*", 4, 4, 4),
         ("/", 0, 0, 5), ("-", 4, 5, 4), ("+", 4, 0, 4), ("-", 2, 5, 5), ("*", 1, 1, 0), ("-", 3, 0, 3), ("*", 0, 1, 0),
         ("*", 0, 2, 0), ("*", 0, 0, 2), ("*", 2, 0, 0), ("+", 0, 5, 0), ("*", 2, 2, 2), ("+", 2, 3, 2), ("+", 2, 1, 2),
         ("+", 0, 1, 1), ("+", 0, 0, 0)]

ok = True
for name, p in (("witness A (Gemini's listing)", A), ("witness B (GPT's listing)", B), ("known 23 (control)", KNOWN)):
    print(name)
    good, why = replay(p, show=(name.startswith("witness A")))
    print("  ->", "PASS" if good else "FAIL", why)
    ok &= good
# broken copies must fail: every single instruction of A changed to another register or operation
bad = 0
fails = 0
for n in range(len(A)):
    for alt in (("+",), ("-",), ("*",), ("/",)):
        op, i, j, k = A[n]
        if alt[0] == op:
            continue
        q = list(A)
        q[n] = (alt[0], i, j, k)
        bad += 1
        fails += not replay(q)[0]
print("broken copies (one operation changed): %d, of them failing: %d" % (bad, fails))
ok &= (fails == bad)
print("ALL AS EXPECTED" if ok else "SOMETHING IS WRONG")
sys.exit(0 if ok else 1)
