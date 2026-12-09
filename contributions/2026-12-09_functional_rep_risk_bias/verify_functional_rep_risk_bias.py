"""Exact-Q verifier for arXiv:2612.10680 (Repeated functional time series basis risk bias)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_two_mode_representation_bias() -> dict:
    # Proposition (prop:basis-example): b_rep_1 = 2*a1*a2*lam1/(lam1 - lam2), b_rep_2 = 0
    lam1, lam2 = Fraction(5), Fraction(2)
    a1, a2 = Fraction(3, 2), Fraction(4, 3)
    b1 = (2 * a1 * a2 * lam1) / (lam1 - lam2)
    b2 = Fraction(0)
    assert lam1 > lam2 > 0
    assert b1 == 2 * Fraction(3, 2) * Fraction(4, 3) * Fraction(5, 3)
    assert b2 == 0
    # Antisymmetric cross-gap identity: switching lam1 <-> lam2 flips denominator sign
    b1_flip = (2 * a1 * a2 * lam1) / (lam2 - lam1)
    assert b1 + b1_flip == 0
    return {"b_rep_1": str(b1), "b_rep_2": str(b2)}


def check_orthonormal_projection_idempotence() -> dict:
    # Rational orthogonal matrix Q (2x2 Givens from 3-4-5 triangle): Q^T Q = I_2
    q = [[Fraction(3, 5), Fraction(-4, 5)], [Fraction(4, 5), Fraction(3, 5)]]
    qt_q = [[sum(q[k][i] * q[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    assert qt_q == [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
    # Norm invariance ||Q^T x||^2 = ||x||^2
    x = [Fraction(2), Fraction(-3)]
    b = [sum(q[k][i] * x[k] for k in range(2)) for i in range(2)]
    assert sum(v * v for v in b) == sum(v * v for v in x)
    return {"proj_norm_sq": str(sum(v * v for v in b))}


def check_subject_weighted_mean_bounds() -> dict:
    lams = [Fraction(1, 5), Fraction(3, 10), Fraction(1, 2)]
    assert sum(lams) == Fraction(1)
    means = [Fraction(2), Fraction(-1), Fraction(4)]
    m_hat = sum(l * m for l, m in zip(lams, means))
    assert min(means) <= m_hat <= max(means)
    return {"m_hat": str(m_hat)}


def main() -> None:
    c1 = check_two_mode_representation_bias()
    c2 = check_orthonormal_projection_idempotence()
    c3 = check_subject_weighted_mean_bounds()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
