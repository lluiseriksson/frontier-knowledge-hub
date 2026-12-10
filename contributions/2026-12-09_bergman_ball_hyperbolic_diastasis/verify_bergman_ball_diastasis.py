#!/usr/bin/env python3
"""Exact verifier for Network Representation Learning in Bergman Ball (arXiv:2612.09932)."""
from fractions import Fraction
import hashlib
import json


def vec_dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def check_bergman_kernel_lagrange_positivity():
    # Eq (eq:diastasis) & (eq:real-diastases):
    # Real Poincare/Bergman kernel k(x, y) = (1 - |x|^2)(1 - |y|^2) / (1 - <x, y>)^2 <= 1!
    # Exact algebraic decomposition:
    #   (1 - <x, y>)^2 - (1 - |x|^2)(1 - |y|^2) == |x - y|^2 - (|x|^2 |y|^2 - <x, y>^2)!
    # And positivity follows because 1 - <x, y> >= 1 - |x||y| and (1 - u*v)^2 - (1 - u^2)(1 - v^2) = (u - v)^2 >= 0!
    pts = [
        [Fraction(1, 3), Fraction(1, 4), Fraction(0)],
        [Fraction(-1, 2), Fraction(1, 5), Fraction(1, 3)],
        [Fraction(2, 5), Fraction(-2, 5), Fraction(1, 5)],
    ]
    checked = 0
    for x in pts:
        for y in pts:
            nx = vec_dot(x, x)
            ny = vec_dot(y, y)
            dxy = vec_dot(x, y)
            assert nx < 1 and ny < 1
            denom = (1 - dxy) ** 2
            num = (1 - nx) * (1 - ny)
            wedge_sq = sum((x[i] * y[j] - x[j] * y[i]) ** 2 for i in range(3) for j in range(i + 1, 3))
            assert nx * ny - dxy * dxy == wedge_sq >= 0
            dist_sq = sum((a - b) ** 2 for a, b in zip(x, y))
            assert denom - num == dist_sq - wedge_sq >= 0
            assert 0 < num / denom <= 1
            checked += 1
    return checked


def check_real_diastasis_cosh_identity():
    vals = []
    for c in [Fraction(1), Fraction(3, 2), Fraction(5, 3)]:
        k = Fraction(1) / (c * c)
        lhs = (2 - k) / k
        rhs = 2 * c * c - 1
        assert lhs == rhs >= 1
        vals.append(str(lhs))
    return vals


def check_softmax_probability_normalization():
    weights = [Fraction(9, 16), Fraction(1, 4), Fraction(3, 8), Fraction(5, 16)]
    Z = sum(weights)
    probs = [w / Z for w in weights]
    assert sum(probs) == 1 and all(p > 0 for p in probs)
    lam = Fraction(7, 3)
    assert [(lam * w) / (lam * Z) for w in weights] == probs
    return str(Z)


def main():
    r1 = check_bergman_kernel_lagrange_positivity()
    r2 = check_real_diastasis_cosh_identity()
    r3 = check_softmax_probability_normalization()
    cert = {
        "paper": "2612.09932",
        "title": "Beyond real hyperbolic space: network representation learning in the Bergman ball",
        "checks": 3,
        "lagrange_pairs": r1,
        "cosh_vals": r2,
        "softmax_Z": r3,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 LAGR={r1} COSH={r2} Z={r3}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
