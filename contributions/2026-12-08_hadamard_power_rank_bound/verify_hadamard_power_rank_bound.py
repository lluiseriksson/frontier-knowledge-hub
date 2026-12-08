"""Zero-float exact-Q verifier for arXiv:2612.11315 (Hadamard Product & Power Rank)."""
from __future__ import annotations

import hashlib
import json
import math
from fractions import Fraction


def q_rank(mat: list[list[Fraction]]) -> int:
    m = [row[:] for row in mat]
    r_count = 0
    rows, cols = len(m), len(m[0])
    for col in range(cols):
        piv = None
        for r in range(r_count, rows):
            if m[r][col] != 0:
                piv = r
                break
        if piv is None:
            continue
        m[r_count], m[piv] = m[piv], m[r_count]
        pv = m[r_count][col]
        m[r_count] = [x / pv for x in m[r_count]]
        for r in range(rows):
            if r != r_count and m[r][col] != 0:
                fac = m[r][col]
                m[r] = [m[r][c] - fac * m[r_count][c] for c in range(cols)]
        r_count += 1
    return r_count


def hadamard(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[a[i][j] * b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def had_pow(a: list[list[Fraction]], k: int) -> list[list[Fraction]]:
    return [[a[i][j] ** k for j in range(len(a[0]))] for i in range(len(a))]


def main() -> None:
    c1 = [[Fraction(u * v) for v in (1, 2, 3, 4)] for u in (1, 2, 3)]
    c2 = [[Fraction(i + 2 * j) for j in (1, 2, 3, 4)] for i in (1, 2, 3)]
    d1 = [[Fraction(u * v + (1 if i == 2 else 0)) for v in (1, 3, 2, 1)] for i, u in enumerate((1, 2, 3))]
    cases = [(c1, c2, 2), (c2, d1, 2), (c2, d1, 3)]
    digests = []
    for a, b, k in cases:
        ra, rb = q_rank(a), q_rank(b)
        ab = hadamard(a, b)
        rab = q_rank(ab)
        assert rab <= ra * rb
        ak = had_pow(a, k)
        rak = q_rank(ak)
        assert rak <= math.comb(ra + k - 1, k)
        digests.append({"ra": ra, "rb": rb, "rab": rab, "rak": rak})

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
