"""The reverse ghost equations of the three groups of targets, one instruction back: which targets are prime, the
factors of the others, and how far each target is from a round number.  Exact arithmetic; no search."""
import sys

sys.stdout.reconfigure(encoding="utf-8")
T = {"1000000007": 1000000007, "1000000012": 1000000012, "2000000014": 2000000014,
     "1000000000039": 1000000000039, "1000000000044": 1000000000044, "2^58-1": 2**58 - 1, "2^58+2": 2**58 + 2}


def prime(n):
    """deterministic Miller-Rabin for n < 3.3 * 10^24"""
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
    for p in small:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d, s = d // 2, s + 1
    for a in small:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def factor(n):
    f, p = [], 2
    while p * p <= n and p < 10**7:
        while n % p == 0:
            f.append(p)
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        f.append(n)
    assert all(prime(x) for x in f), f
    return f


ROUND = [("10^9", 10**9), ("10^12", 10**12), ("2^58", 2**58), ("2^30", 2**30), ("2^40", 2**40), ("5^13", 5**13),
         ("3^19", 3**19), ("2*10^9", 2 * 10**9)]
for name, t in T.items():
    near = min(ROUND, key=lambda r: abs(t - r[1]))
    print("%-14s prime: %-5s factors: %-45s nearest round number: %s %+d" % (
        name, prime(t), " * ".join(map(str, factor(t))), near[0], t - near[1]))
