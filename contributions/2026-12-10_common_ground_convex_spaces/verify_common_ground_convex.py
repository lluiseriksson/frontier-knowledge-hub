"""Exact zero-float verifier for arXiv:2612.09331 (Common Ground Is Convex)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: lem:pullback anisotropic Mahalanobis norm ||v||_M^2 = ||A v||_2^2 for M = A^T A
    A = [[Fraction(2), Fraction(1)], [Fraction(0), Fraction(3)]]
    M = [[sum(A[k][i] * A[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    v = [Fraction(1, 2), Fraction(-2, 3)]
    Av = [sum(A[i][j] * v[j] for j in range(2)) for i in range(2)]
    norm_Av = sum(c * c for c in Av)
    norm_M = sum(v[i] * M[i][j] * v[j] for i in range(2) for j in range(2))
    assert norm_Av == norm_M >= Fraction(0)
    checks += 1

    # Check 2: lem:antieigen Kantorovich anti-eigenvalue inequality:
    # (v^T M v)^2 * (lmin + lmax)^2 >= 4 * lmin * lmax * ||v||^2 * ||M v||^2
    for lmin, lmax in [(Fraction(1), Fraction(4)), (Fraction(2), Fraction(5))]:
        for vx, vy in [(Fraction(1), Fraction(1)), (Fraction(3, 2), Fraction(-1, 2)), (Fraction(2), Fraction(1))]:
            v2 = vx ** 2 + vy ** 2
            Mv2 = (lmin * vx) ** 2 + (lmax * vy) ** 2
            vMv = lmin * (vx ** 2) + lmax * (vy ** 2)
            diff = ((lmin + lmax) ** 2) * (vMv ** 2) - 4 * lmin * lmax * v2 * Mv2
            expected_sq = ((lmax - lmin) * (lmin * (vx ** 2) - lmax * (vy ** 2))) ** 2
            assert diff == expected_sq >= Fraction(0)
    checks += 1

    # Check 3: Convexity of protected Voronoi cell C_M(i) along affine segment
    p_i = [Fraction(0), Fraction(0)]
    p_j = [Fraction(2), Fraction(0)]
    x_a = [Fraction(1, 2), Fraction(1)]
    x_b = [Fraction(3, 4), Fraction(-1, 2)]
    lam = Fraction(2, 5)
    x_mid = [lam * a + (1 - lam) * b for a, b in zip(x_a, x_b)]
    for x_pt in (x_a, x_b, x_mid):
        d_i = sum((x_pt[r] - p_i[r]) * M[r][c] * (x_pt[c] - p_i[c]) for r in range(2) for c in range(2))
        d_j = sum((x_pt[r] - p_j[r]) * M[r][c] * (x_pt[c] - p_j[c]) for r in range(2) for c in range(2))
        assert d_i <= d_j
    checks += 1

    payload = {
        "norm_M": str(norm_M),
        "kantorovich_diff": str(diff),
        "x_mid_0": str(x_mid[0]),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
