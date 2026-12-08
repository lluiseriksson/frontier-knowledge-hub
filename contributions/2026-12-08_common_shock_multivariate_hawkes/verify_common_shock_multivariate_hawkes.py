"""Exact zero-float verifier for arXiv:2612.11615 (Common shock multivariate Hawkes processes)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def mat_vec_mul(m: list[list[Fraction]], v: list[Fraction]) -> list[Fraction]:
    return [sum(row[j] * v[j] for j in range(len(v))) for row in m]


def mat_sub_2x2(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[a[i][j] - b[i][j] for j in range(2)] for i in range(2)]


def mat_inv_2x2(m: list[list[Fraction]]) -> list[list[Fraction]]:
    det = m[0][0] * m[1][1] - m[0][1] * m[1][0]
    assert det != 0
    return [
        [m[1][1] / det, -m[0][1] / det],
        [-m[1][0] / det, m[0][0] / det],
    ]


def main() -> None:
    checks = 0
    results: dict[str, object] = {}

    # 1. Exact Leontief Hawkes branching inflation matrix (I_d - K)^{-1} Q (eq:intro_lln):
    # For spectral radius rho(K) < 1, (I - K) has strictly positive inverse sum_{m >= 0} K^m.
    # Test subcritical 2x2 matrix K with pure self-excitation vs cross-excitation:
    k_self = [[Fraction(1, 3), Fraction(0)], [Fraction(0), Fraction(1, 4)]]
    k_cross = [[Fraction(1, 4), Fraction(1, 8)], [Fraction(1, 6), Fraction(1, 5)]]
    id2 = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]

    for name, k_mat in [("self_only", k_self), ("cross_active", k_cross)]:
        m_inv = mat_inv_2x2(mat_sub_2x2(id2, k_mat))
        # Check nonnegativity & entrywise domination (I - K)^{-1} >= I
        for i in range(2):
            for j in range(2):
                assert m_inv[i][j] >= id2[i][j]
        # Verify exact (I - K) * (I - K)^{-1} == I
        prod = [
            [
                sum(mat_sub_2x2(id2, k_mat)[i][r] * m_inv[r][j] for r in range(2))
                for j in range(2)
            ]
            for i in range(2)
        ]
        assert prod == id2
        # Apply to common-shock loading Q = [[1], [1]] and baseline rate mu0 = [3/2]:
        base = [Fraction(3, 2), Fraction(3, 2)]
        mean_rate = mat_vec_mul(m_inv, base)
        assert all(x >= y for x, y in zip(mean_rate, base))
        checks += 1
    results["leontief_inflation_verified"] = True

    # 2. Exact triangular Epps-effect integral (eq:intro_epps) for piecewise uniform delay density:
    # Let D = L^k - L^l have uniform density 1/(2*B) on [-B, B].
    # Compute int_{-B}^B (1 - |s|/Delta)_+ * (1/(2*B)) ds in exact rationals!
    # - When Delta <= B: int_{-Delta}^{Delta} (1 - |s|/Delta)/(2B) ds = Delta / (2*B) -> vanishes linearly as Delta -> 0!
    # - When Delta >= B: int_{-B}^B (1 - |s|/Delta)/(2B) ds = 1 - B / (2*Delta) -> converges to 1 as Delta -> infty!
    b_bound = Fraction(2)
    epps_curve: list[str] = []
    for delta in [Fraction(1, 4), Fraction(1, 2), Fraction(1), Fraction(2), Fraction(4), Fraction(16)]:
        if delta <= b_bound:
            epps = delta / (2 * b_bound)
        else:
            epps = Fraction(1) - b_bound / (2 * delta)
        assert 0 < epps < 1
        epps_curve.append(str(epps))
        checks += 1
    # Verify monotone increasing in sampling scale Delta!
    vals = [Fraction(x) for x in epps_curve]
    assert all(u < v for u, v in zip(vals, vals[1:]))
    results["epps_triangular_curve"] = epps_curve

    # 3. Verify purely self-exciting decoupling (Remark after eq:intro_epps):
    # If K is diagonal, (I - K)^{-1} is diagonal => marginal intensity depends ONLY on own component's jumps + common shocks!
    inv_self = mat_inv_2x2(mat_sub_2x2(id2, k_self))
    assert inv_self[0][1] == 0 and inv_self[1][0] == 0
    assert inv_self[0][0] == Fraction(3, 2) and inv_self[1][1] == Fraction(4, 3)
    checks += 1

    cert_payload = json.dumps(results, sort_keys=True)
    cert_sha = hashlib.sha256(cert_payload.encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
