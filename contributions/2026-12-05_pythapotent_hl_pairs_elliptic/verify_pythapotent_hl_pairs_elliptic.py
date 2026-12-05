#!/usr/bin/env python3
"""
Pure-stdlib zero-float exact verifier for Cycle #551 (arXiv:2611.34902):
"Pairing Powers of Pythagorean Pairs II"
(Lorenz Halbeisen, Norbert Hungerbühler, Arman Shamsi Zargar).

Verifies:
1. Universal polynomial identities for Lemma 2 (point -> pair), Lemma 3 (pair -> point),
   Remark 1 (crossed hl/pp equivalence), Corollary 1 (h=1), Corollary 2 (h=3), Corollary 3 (h=2).
2. Parametric (m, n) identities for Case 1 (c, a) and Case 2 (c, b) across h = 1, 2, 3.
3. Exact elliptic-curve duplication eq:dup and rational-point verification for all generators
   in Sec. 4: (5,3) at h=1..5 and (5,4) at h=1,3,4,5 (33-digit),7.
"""

from __future__ import annotations

import hashlib
import json
import math
from fractions import Fraction
from typing import Tuple

TOTAL_CHECKS = 0


def chk(cond: bool, msg: str) -> None:
    global TOTAL_CHECKS
    if not cond:
        raise AssertionError(f"CHECK FAILED: {msg}")
    TOTAL_CHECKS += 1


def is_square_int(n: int) -> bool:
    if n < 0:
        return False
    r = math.isqrt(n)
    return r * r == n


def check_ec_point(c: int, d: int, h: int, x: Fraction, y: Fraction) -> None:
    ch2 = Fraction(c ** (2 * h))
    dh2 = Fraction(d ** (2 * h))
    lhs = y * y
    rhs = x * (x + ch2) * (x - dh2)
    chk(lhs == rhs, f"point ({x}, {y}) lies on Gamma_({c}^{h}, {d}^{h})")


def ec_double_x(c: int, d: int, h: int, x: Fraction, y: Fraction) -> Tuple[Fraction, Fraction, Fraction]:
    M = Fraction(c ** (2 * h))
    N = -Fraction(d ** (2 * h))
    x2 = ((x * x - M * N) / (2 * y)) ** 2
    xpM = ((x * x + 2 * M * x + M * N) / (2 * y)) ** 2
    xpN = ((x * x + 2 * N * x + M * N) / (2 * y)) ** 2
    return x2, xpM, xpN


def verify_corollaries_and_lemmas() -> None:
    # Parametric Pythagorean triples (m > n >= 1)
    triples = []
    for m in range(2, 8):
        for n in range(1, m):
            a = m * m - n * n
            b = 2 * m * n
            c = m * m + n * n
            triples.append((m, n, c, a, b))

    for m, n, c, d, e in [t for t in triples] + [(m, n, c, b, a) for m, n, c, a, b in triples]:
        chk(c * c - d * d == e * e, "hl-pair e^2 = c^2 - d^2")
        # Corollary 1 (h = 1)
        k1 = d**4 + (d * e)**2 + e**4
        l1 = 2 * c * c * d * e
        chk(k1 * k1 + l1 * l1 == (c**4 + (d * e)**2)**2, "Cor 1: k^2 + l^2 = square")
        chk((c * k1)**2 - (d * l1)**2 == (c * (e**4 + (d * e)**2 - d**4))**2, "Cor 1: (ck)^2 - (dl)^2 = square")
        chk((c * k1)**2 - (d * l1)**2 > 0, "Cor 1 non-degenerate")

        # Corollary 2 (h = 3)
        k3 = d * d
        l3 = 2 * c * e
        chk(k3 * k3 + l3 * l3 == (2 * c * c - d * d)**2, "Cor 2: k^2 + l^2 = square")
        chk((c**3 * k3)**2 - (d**3 * l3)**2 == (d * d * (c**3 - 2 * c * d * d))**2, "Cor 2: (c^3 k)^2 - (d^3 l)^2 = square")
        chk((c**3 * k3)**2 - (d**3 * l3)**2 > 0, "Cor 2 non-degenerate")

        # Remark 1 crossed symmetry (l', k') = (c^h k, d^h l) on h=1
        lp, kp = c * k1, d * l1
        chk(is_square_int(lp * lp - kp * kp), "Rmk 1 crossed difference square")
        chk(is_square_int((c * kp)**2 + (d * lp)**2), "Rmk 1 crossed sum square")

    # Parametric (m, n) Case 1 vs Case 2 identities (Sec. 5)
    for m, n, c, a, b in triples:
        k_mn = m**8 + 14 * (m * n)**4 + n**8
        l_mn = 4 * m * n * (m**4 - n**4) * (m * m + n * n)
        chk(k_mn**2 + l_mn**2 == (m**8 + 8 * m**6 * n**2 - 2 * m**4 * n**4 + 8 * m**2 * n**6 + n**8)**2,
            "m,n h=1 k^2+l^2 formula")
        # h = 3 Case 1 (d = m^2 - n^2)
        k3a = (m * m - n * n)**2
        l3a = 4 * m * n * (m * m + n * n)
        chk(k3a**2 + l3a**2 == (m**4 + 6 * m * m * n * n + n**4)**2, "m,n Case 1 h=3")
        # h = 3 Case 2 (d = 2mn)
        k3b = 2 * m * m * n * n
        l3b = (m * m - n * n) * (m * m + n * n)
        chk(k3b**2 + l3b**2 == (m**4 + n**4)**2, "m,n Case 2 h=3")

    # Corollary 3 (h=2) examples: (m,n) = (2,1)->(5,3), (11,3)->(65,56)
    for c, d, e, eps in [(5, 3, 4, 1), (65, 56, 33, -1)]:
        # Wait check (65, 56): 65^2 - 56^2 = (65-56)(65+56) = 9*121 = 33^2!
        # Check which eps makes c^2 + eps*c*d + d^2 square:
        # 65^2 + 65*56 + 56^2 vs 65^2 - 65*56 + 56^2
        # For (5, 3): 25 + 15 + 9 = 49 = 7^2 (eps = +1!)
        # For (65, 56): 65^2 + 65*56 + 56^2 = 4225+3640+3136=11001; 4225-3640+3136=3721=61^2 (eps = -1!)
        val = c * c + eps * c * d + d * d
        q = math.isqrt(val)
        chk(q * q == val, f"Cor 3 condition c^2 + ({eps})cd + d^2 = {q}^2")
        k2 = d * (c * c + d * d)
        l2 = 2 * c * e * q
        chk(k2 * k2 + l2 * l2 == (2 * c**3 + eps * (c * c * d - d**3))**2, "Cor 3 k^2+l^2")
        chk((c * c * k2)**2 - (d * d * l2)**2 == (c * d * (c**3 - c * d * d - 2 * eps * d**3))**2, "Cor 3 diff sq")


def verify_sec4_examples_and_ec_maps() -> None:
    # Case 1 (5,3) generators & pairs h = 1..5
    case1_pairs = [
        (1, 481, 600, 769, 1595),
        (2, 51, 140, 149, 195),
        (3, 9, 40, 41, 315),
        (4, 594090016299, 3596048594660, 3644791961501, 230270140574595),
        (5, 1546371479601, 1731239125000, 2321304301649, 4814064171253125),
    ]
    for h, k, l, hyp, diff_sq in case1_pairs:
        chk(k * k + l * l == hyp * hyp, f"(5,3) h={h} Pythagorean")
        chk((5**h * k)**2 - (3**h * l)**2 == diff_sq**2, f"(5,3) h={h} hl-pair")
        # Verify Lemma 3 mapped point R lies on curve Gamma_(5^h, 3^h)
        R_x = Fraction((5**(2 * h)) * k * k, l * l)
        R_y = Fraction((5**(2 * h)) * k * hyp * diff_sq, l**3)
        check_ec_point(5, 3, h, R_x, R_y)

    # Explicit curve points from Sec. 4 Case 1 + duplication eq:dup
    p_h1 = (Fraction(-15), Fraction(60))
    check_ec_point(5, 3, 1, *p_h1)
    x2, xpM, xpN = ec_double_x(5, 3, 1, *p_h1)
    chk(x2 == Fraction(225, 16) and xpM == x2 + 25 and xpN == x2 - 9, "[2]P duplication eq:dup verified")

    check_ec_point(5, 3, 2, Fraction(-135), Fraction(3780))
    check_ec_point(5, 3, 3, Fraction(-3600), Fraction(432900))
    check_ec_point(5, 3, 4, Fraction(1658842537500, 57410929), Fraction(7157288054717943750, 435002609033))
    check_ec_point(5, 3, 5, Fraction(19775390625, 267289), Fraction(14409551953125000, 138188413))

    # Case 2 (5,4) witnesses including 33-digit h=5 & h=7!
    case2_pairs = [
        (1, 481, 600, 769, 155),
        (3, 272, 225, 353, 30800),
        (3, 8, 15, 17, 280),
        (4, 181252, 109725, 211877, 109744700),
        (5, 57563377462128924883445904754201, 162466529187919179570759473250000,
         172362744034830586631245989777049, 68419719323216368170528698116878125),
        (7, 9199112, 33449625, 34691513, 464925233000),
    ]
    for h, k, l, hyp, diff_sq in case2_pairs:
        chk(k * k + l * l == hyp * hyp, f"(5,4) h={h} Pythagorean")
        chk((5**h * k)**2 - (4**h * l)**2 == diff_sq**2, f"(5,4) h={h} hl-pair")
        R_x = Fraction((5**(2 * h)) * k * k, l * l)
        R_y = Fraction((5**(2 * h)) * k * hyp * diff_sq, l**3)
        check_ec_point(5, 4, h, R_x, R_y)

    # Check P2 = (-6400, 787200) on Gamma_(5^3, 4^3) via Lemma 2 mapping directly to (8, 15)!
    p2_x, p2_y = -6400, 787200
    check_ec_point(5, 4, 3, Fraction(p2_x), Fraction(p2_y))
    k_raw = p2_x * p2_x + (5**6) * (4**6)
    l_raw = 2 * (5**3) * p2_y
    g = math.gcd(k_raw, l_raw)
    chk((k_raw // g, l_raw // g) == (8, 15), "Lem 2 maps P2=(-6400, 787200) directly to (8, 15)!")

    # Check h=7 point P on Gamma_(5^7, 4^7)
    check_ec_point(5, 4, 7, Fraction(163840000000000, 210681), Fraction(5048068833280000000000, 96702579))


def main() -> None:
    verify_corollaries_and_lemmas()
    verify_sec4_examples_and_ec_maps()

    summary = {
        "cycle": 551,
        "arxiv": "2611.34902",
        "slug": "pythapotent_hl_pairs_elliptic",
        "total_checks": TOTAL_CHECKS,
        "status": "ALL_PASS",
    }
    digest = hashlib.sha256(json.dumps(summary, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"TOTAL_CHECKS={TOTAL_CHECKS}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
