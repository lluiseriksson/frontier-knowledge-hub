#!/usr/bin/env python3
"""Exact zero-float verifier for Wave DE-2 (arXiv:2612.02228, Zhuowei Liu):
Norm convergence of generalized polynomial ergodic averages.

Verifies in exact integer/rational arithmetic:
1. Discrete Heisenberg group H_3(Z) (prototypical step-2 nilpotent group):
   (x1, y1, z1) * (x2, y2, z2) = (x1 + x2, y1 + y2, z1 + z2 + x1*y2):
   - Exact group associativity, identity, inverse, commutator
     [g1, g2] = (0, 0, x1*y2 - x2*y1), and step-2 nilpotency [[g1, g2], g3] == (0, 0, 0)!
2. Exact Weyl-Leibman finite-difference degree reduction on polynomial ergodic
   exponents:
   - Quadratic P(n) = a*n^2 + b*n + c: Delta_{h2} Delta_{h1} P(n) == 2*a*h1*h2 (constant in n!).
   - Cubic P(n) = a*n^3 + b*n^2 + c*n + d: Delta_{h3} Delta_{h2} Delta_{h1} P(n) == 6*a*h1*h2*h3!
3. Exact Folner-interval shift invariance defect for unitary ergodic averages:
   For A_N(f) = (1/N) sum_{k=0}^{N-1} U^k f on finite cyclic shift orbits,
   N*(U A_N(f) - A_N(f)) == U^N f - f and ||U A_N(f) - A_N(f)||_2^2 <= 4*||f||_2^2 / N^2!
"""

from fractions import Fraction
import hashlib
import json


def qdiv(a, b):
    b = Fraction(b)
    return Fraction(a) * Fraction(b.denominator, b.numerator)


def h_mul(g1, g2):
    return (g1[0] + g2[0], g1[1] + g2[1], g1[2] + g2[2] + g1[0] * g2[1])


def h_inv(g):
    return (-g[0], -g[1], -g[2] + g[0] * g[1])


def h_comm(g1, g2):
    return h_mul(h_mul(g1, g2), h_mul(h_inv(g1), h_inv(g2)))


def run_all():
    checks = {}

    # 1. Discrete Heisenberg group H_3(Z) step-2 nilpotency
    elems = [
        (0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 2, -1),
        (-2, 3, 5), (3, -1, 2), (2, 2, 0),
    ]
    h3_checks = 0
    for g1 in elems:
        assert h_mul(g1, h_inv(g1)) == (0, 0, 0)
        assert h_mul(h_inv(g1), g1) == (0, 0, 0)
        for g2 in elems:
            c12 = h_comm(g1, g2)
            assert c12 == (0, 0, g1[0] * g2[1] - g2[0] * g1[1])
            for g3 in elems:
                assert h_mul(h_mul(g1, g2), g3) == h_mul(g1, h_mul(g2, g3))
                # Step-2 nilpotency: [[g1, g2], g3] == (0, 0, 0)
                assert h_comm(c12, g3) == (0, 0, 0)
                h3_checks += 1
    checks["heisenberg_step2_nilpotent_checks"] = h3_checks

    # 2. Exact Weyl-Leibman finite-difference degree reduction (quadratic & cubic)
    diff_checks = 0
    for a in (-3, 1, 4):
        for b in (-2, 5):
            for c in (0, 3):
                for d in (-1, 2):
                    P2 = lambda n, a=a, b=b, c=c: a * n * n + b * n + c
                    P3 = lambda n, a=a, b=b, c=c, d=d: a * n ** 3 + b * n * n + c * n + d
                    for h1, h2, h3 in [(1, 2, 3), (-2, 3, 1), (4, -1, 2)]:
                        for n in (-3, 0, 5):
                            d2 = (P2(n + h1 + h2) - P2(n + h2)) - (P2(n + h1) - P2(n))
                            assert d2 == 2 * a * h1 * h2
                            # 3rd iterated difference of cubic
                            d1_fn = lambda m: P3(m + h1) - P3(m)
                            d2_fn = lambda m: d1_fn(m + h2) - d1_fn(m)
                            d3 = d2_fn(n + h3) - d2_fn(n)
                            assert d3 == 6 * a * h1 * h2 * h3
                            diff_checks += 1
    checks["weyl_finite_difference_checks"] = diff_checks

    # 3. Exact Folner shift-invariance defect on cyclic shift space Z/LZ
    folner_checks = 0
    for L in (5, 7, 11):
        f = [Fraction(3 * k - L, 2) for k in range(L)]
        norm_f2 = sum(x * x for x in f)
        for N in (1, 2, 4, 8, 15):
            # A_N(f)[j] = (1/N) sum_{k=0}^{N-1} f[(j + k) % L]
            AN = [qdiv(sum(f[(j + k) % L] for k in range(N)), N) for j in range(L)]
            UAN = [AN[(j + 1) % L] for j in range(L)]
            UNf = [f[(j + N) % L] for j in range(L)]
            for j in range(L):
                assert N * (UAN[j] - AN[j]) == UNf[j] - f[j]
            defect_norm2 = sum((UAN[j] - AN[j]) ** 2 for j in range(L))
            assert N * N * defect_norm2 <= 4 * norm_f2
            folner_checks += 1
    checks["folner_shift_invariance_checks"] = folner_checks

    payload = json.dumps(checks, sort_keys=True)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"CHECKS: {payload}")
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    run_all()
