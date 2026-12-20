#!/usr/bin/env python3
"""Verification script for the A403386 cube-rolling argument.

Uses only the Python standard library.  It checks:
  1. the explicit permutation model of the rolls;
  2. that the two-step products generate A_4 and contain the identity and
     two 3-cycles;
  3. that the 12 x 12 two-step operator A(0) has characteristic polynomial
     x^3 (x - 4)^8 (x - 16), so the compression to the mean-zero space has
     norm 4;
  4. by direct enumeration that the first terms agree with OEIS A403386;
  5. the trivial identity  a(n) = A002894(n)/12 + remainder  numerically for
     small n (the remainder is not small at small n).
"""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations
from math import comb

# ---------------------------------------------------------------- group tools
def compose(p, q):
    """Return p after q: (p o q)(i) = p[q[i]]."""
    return tuple(p[q[i]] for i in range(4))

def inverse(p):
    r = [0] * 4
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)

def order(p):
    e = tuple(range(4))
    x, k = p, 1
    while x != e:
        x = compose(p, x)
        k += 1
    return k

def cycles(p):
    """Cycle decomposition of a permutation of 0..3, in 1-based notation."""
    seen, out = set(), []
    for i in range(4):
        if i in seen:
            continue
        c, x = [], i
        while x not in seen:
            seen.add(x)
            c.append(x + 1)
            x = p[x]
        if len(c) > 1:
            out.append(tuple(c))
    return out

def parity(p):
    inv = sum(1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j])
    return inv % 2

def generated_closure(gens):
    G = {tuple(range(4))}
    changed = True
    while changed:
        changed = False
        for x in list(G):
            for g in gens:
                y = compose(g, x)
                if y not in G:
                    G.add(y)
                    changed = True
    return G

# ------------------------------------------------------- cube-roll group model
# 0-based; 1-based cycles are (1 3 4 2) and (1 2 3 4).
rN = (2, 0, 3, 1)   # (1 3 4 2)
rE = (1, 2, 3, 0)   # (1 2 3 4)
D = {"N": rN, "S": inverse(rN), "E": rE, "W": inverse(rE)}
EID = tuple(range(4))

assert order(rN) == 4 and order(rE) == 4
assert order(compose(rE, rN)) == 3
assert cycles(rN) == [(1, 3, 4, 2)]
assert cycles(rE) == [(1, 2, 3, 4)]
assert len(generated_closure(list(D.values()))) == 24, "r_N,r_E should generate S_4"

# two-step products in the same order as the proof: first direction a, second b -> r_a r_b
pair_counts = Counter()
for a, ra in D.items():
    for b, rb in D.items():
        pair_counts[compose(ra, rb)] += 1
assert sum(pair_counts.values()) == 16
assert len(pair_counts) == 11
assert pair_counts[EID] == 4
assert cycles(compose(rN, inverse(rE))) == [(1, 2, 3)]   # r_N r_W
assert cycles(compose(inverse(rE), inverse(rN))) == [(2, 3, 4)]  # r_W r_S
assert len(generated_closure(list(pair_counts))) == 12, "support should generate A_4"

A4 = [p for p in permutations(range(4)) if parity(p) == 0]
idx = {g: i for i, g in enumerate(A4)}
n = len(A4)
assert n == 12

# 12 x 12 integer matrix of L(A(0)) = sum_q m(q) L_q, where A(0) = sum_q m(q) q.
# L_q sends delta_g to delta_{q g}.
M = [[0] * n for _ in range(n)]
for g in A4:
    col = idx[g]
    for q, m in pair_counts.items():
        row = idx[compose(q, g)]
        M[row][col] += m
assert all(sum(row) == 16 for row in M)

# ------------------------------------------------- exact characteristic poly
def matmul(A, B):
    n, m, k = len(A), len(B[0]), len(B)
    return [[sum(A[i][t] * B[t][j] for t in range(k)) for j in range(m)] for i in range(n)]

def trace(A):
    return sum(A[i][i] for i in range(len(A)))

def charpoly_int(A):
    """Faddeev-LeVerrier for an integer matrix, returning low-to-high coeffs."""
    n = len(A)
    c = [0] * (n + 1)
    c[n] = 1
    B = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    for k in range(1, n + 1):
        AB = matmul(A, B)
        val = -trace(AB)
        assert val % k == 0
        c[n - k] = val // k
        B = AB
        for i in range(n):
            B[i][i] += c[n - k]
    return c

def poly_mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out

def poly_pow(a, k):
    out = [1]
    for _ in range(k):
        out = poly_mul(out, a)
    return out

cp = charpoly_int(M)
expected = poly_mul([0, 0, 0, 1], poly_pow([-4, 1], 8))
expected = poly_mul(expected, [-16, 1])
assert cp == expected, (cp, expected)

# ------------------------------------------------ direct enumeration of walks
# states: ((x,y), orientation) -> count. Orientation update: new = r_d * old.
steps = []
for name, (dx, dy), r in [
    ("N", (0, 1), rN),
    ("S", (0, -1), inverse(rN)),
    ("E", (1, 0), rE),
    ("W", (-1, 0), inverse(rE)),
]:
    steps.append(((dx, dy), r))

states = {((0, 0), EID): 1}
enumerated = {0: 1}
checked = {0}
for t in range(1, 13):
    nxt = defaultdict(int)
    for ((x, y), g), cnt in states.items():
        for (dx, dy), r in steps:
            nxt[((x + dx, y + dy), compose(r, g))] += cnt
    states = nxt
    if t % 2 == 0:
        nn = t // 2
        a_val = states.get(((0, 0), EID), 0)
        enumerated[nn] = a_val
        checked.add(nn)

oeis_A403386 = [1, 4, 28, 232, 2108, 20464]  # n = 0..5
for nn, val in enumerate(oeis_A403386):
    assert enumerated[nn] == val, (nn, enumerated[nn], val)

print("Model and first terms agree with A403386 for n = 0..5:", oeis_A403386)
print("r_N =", cycles(rN), " r_E =", cycles(rE))
print("support size of two-step products =", len(pair_counts),
      "; identity multiplicity =", pair_counts[EID])
print("charpoly(A(0)) = x^3 (x-4)^8 (x-16): verified")
print("On the mean-zero space, the two-step operator therefore has norm 4.")
print()
print("n | a(n) | A002894(n)/12 | 12*a(n)/A002894(n)-1")
for nn in range(6):
    A = comb(2 * nn, nn) ** 2
    print(f"{nn:2d} | {enumerated[nn]:8d} | {Fraction(A,12)} | "
          f"{float(Fraction(12 * enumerated[nn], A) - 1): .6f}")
