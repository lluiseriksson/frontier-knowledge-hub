#!/usr/bin/env python3
"""Exact verifier for Lorentz Prefix Entailment Cones & Hyperbolic Metric (arXiv:2612.09884)."""
from fractions import Fraction
import hashlib
import json


def lorentz_inner(x, y):
    # Eq (<x, y>_L): -x0 y0 + sum_{j>=1} xj yj
    return -x[0] * y[0] + sum(a * b for a, b in zip(x[1:], y[1:]))


def check_lorentz_hyperboloid_and_reverse_cs():
    # Exact rational points on the upper sheet of the 2D hyperboloid x0^2 - x1^2 - x2^2 = 1:
    # Parametrization via stereographic rational coordinates (t, u): x = ((1 + t^2 + u^2)/(1 - t^2 - u^2), 2t/(...), 2u/(...))
    def hyp_pt(t, u):
        s2 = t * t + u * u
        assert s2 < 1
        d = 1 - s2
        return [Fraction(1 + s2, d), Fraction(2 * t, d), Fraction(2 * u, d)]

    pts = [
        hyp_pt(Fraction(0), Fraction(0)),
        hyp_pt(Fraction(1, 2), Fraction(1, 3)),
        hyp_pt(Fraction(-1, 3), Fraction(1, 4)),
        hyp_pt(Fraction(2, 5), Fraction(-1, 5)),
    ]
    for x in pts:
        assert lorentz_inner(x, x) == -1
        assert x[0] >= 1

    # Reverse Cauchy-Schwarz on hyperboloid: -<x, y>_L >= 1 identically for all pairs, with equality iff x == y!
    pairs_checked = 0
    max_neg_ip = Fraction(0)
    for i, x in enumerate(pts):
        for j, y in enumerate(pts):
            neg_ip = -lorentz_inner(x, y)
            if i == j:
                assert neg_ip == 1
            else:
                assert neg_ip > 1
            # Verify 2D wedge determinant identity: (-<x, y>_L)^2 - 1 >= 0!
            assert neg_ip * neg_ip - 1 >= 0
            max_neg_ip = max(max_neg_ip, neg_ip)
            pairs_checked += 1
    return pairs_checked, str(max_neg_ip)


def check_lorentz_boost_invariance():
    # Verify SO^+(1, 1) rational Lorentz boost B(beta): [[c, s], [s, c]] preserves <x, y>_L!
    # c = (1 + t^2)/(1 - t^2), s = 2t/(1 - t^2) => c^2 - s^2 = 1 identically.
    t = Fraction(1, 3)
    c = Fraction(1 + t * t, 1 - t * t)
    s = Fraction(2 * t, 1 - t * t)
    assert c * c - s * s == 1
    def boost(v):
        return [c * v[0] + s * v[1], s * v[0] + c * v[1], v[2]]
    x = [Fraction(5, 3), Fraction(4, 3), Fraction(0)]
    y = [Fraction(13, 5), Fraction(0), Fraction(12, 5)]
    assert lorentz_inner(x, x) == -1 and lorentz_inner(y, y) == -1
    bx, by = boost(x), boost(y)
    assert lorentz_inner(bx, by) == lorentz_inner(x, y)
    assert lorentz_inner(bx, bx) == -1
    return str(c), str(lorentz_inner(bx, by))


def check_prefix_entailment_monotonicity():
    # Prefix cone nested probability monotonicity: p(s | q) = prod_{m=1}^M p_m
    # Check partial prefix products decrease monotonically as M grows with 0 < p_m <= 1!
    probs = [Fraction(4, 5), Fraction(3, 4), Fraction(2, 3), Fraction(5, 6)]
    prefixes = []
    acc = Fraction(1)
    for p in probs:
        assert 0 < p <= 1
        acc *= p
        assert all(acc <= prev for prev in prefixes)
        prefixes.append(acc)
    return [str(v) for v in prefixes]


def main():
    r1 = check_lorentz_hyperboloid_and_reverse_cs()
    r2 = check_lorentz_boost_invariance()
    r3 = check_prefix_entailment_monotonicity()
    cert = {
        "paper": "2612.09884",
        "title": "Lorentz Prefix Entailment Cones for Hyperbolic Generative Product Retrieval",
        "checks": 3,
        "pairs": r1[0],
        "max_ip": r1[1],
        "boost_ip": r2[1],
        "prefixes": r3,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 PAIRS={r1[0]} MAXIP={r1[1]} BOOST={r2[1]}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
