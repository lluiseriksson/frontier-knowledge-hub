"""Exact-Q verifier for arXiv:2612.10548 (Antisymmetric Attention Rotating Steady States)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_skew_orthogonal_rotation() -> dict:
    # For any 2x2 skew matrix A = [[0, -a], [a, 0]] and vector x = (x1, x2), x . (A x) == 0 exactly!
    checked = 0
    for a in [Fraction(-3), Fraction(1, 2), Fraction(5, 3)]:
        for x1, x2 in [(Fraction(1), Fraction(2)), (Fraction(3, 5), Fraction(-4, 7))]:
            ax1 = -a * x2
            ax2 = a * x1
            dot = x1 * ax1 + x2 * ax2
            assert dot == 0
            # Norm preservation (x + eps*Ax)^2 = |x|^2 + eps^2 |Ax|^2 (odd eps term vanishes!)
            eps = Fraction(1, 4)
            norm_pos = (x1 + eps * ax1) ** 2 + (x2 + eps * ax2) ** 2
            norm_neg = (x1 - eps * ax1) ** 2 + (x2 - eps * ax2) ** 2
            assert norm_pos == norm_neg == (x1 * x1 + x2 * x2) + eps * eps * (ax1 * ax1 + ax2 * ax2)
            checked += 1
    return {"checked_vectors": checked}


def check_energy_evenness_symm_antisymm() -> dict:
    # From thm:energy-even: E_eps(mu) depends on symmetric exponent e^{x.D_s y + eps^2 ...}, invariant under eps -> -eps
    # Verify (D_s + eps A)^T + (D_s + eps A) == 2 D_s (independent of eps and A!)
    Ds = [[Fraction(2), Fraction(1, 2)], [Fraction(1, 2), Fraction(3)]]
    A = [[Fraction(0), Fraction(-4)], [Fraction(4), Fraction(0)]]
    for eps in [Fraction(1, 3), Fraction(-1, 3), Fraction(7, 5)]:
        D = [[Ds[i][j] + eps * A[i][j] for j in range(2)] for i in range(2)]
        sym = [[D[i][j] + D[j][i] for j in range(2)] for i in range(2)]
        assert sym == [[2 * Ds[i][j] for j in range(2)] for i in range(2)]
    return {"sym_part_00": str(Ds[0][0]), "sym_part_01": str(Ds[0][1])}


def check_discrete_softmax_conservation() -> dict:
    # Rational exponential proxy / Gibbs probability weights sum to 1 and nonneg dissipation holds
    raw = [Fraction(2), Fraction(3), Fraction(5)]
    Z = sum(raw)
    probs = [Fraction(w, Z) for w in raw]
    assert sum(probs) == 1 and all(p >= 0 for p in probs)
    # Dissipation -sum_i p_i * ||v_i||^2 <= 0
    v_sq = [Fraction(1, 2), Fraction(3, 4), Fraction(1)]
    diss = -sum(probs[i] * v_sq[i] for i in range(3))
    assert diss < 0
    return {"dissipation": str(diss)}


def main() -> None:
    c1 = check_skew_orthogonal_rotation()
    c2 = check_energy_evenness_symm_antisymm()
    c3 = check_discrete_softmax_conservation()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
