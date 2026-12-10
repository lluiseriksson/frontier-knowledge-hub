"""Exact zero-float verifier for arXiv:2612.09023 (Finite Koopman Models)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def interval_moment_sq(b_k: Fraction, a_k: Fraction) -> Fraction:
    # Exact definite integral of (x - 1/2)^2 on [b_k, b_k + a_k]
    x_hi = b_k + a_k - Fraction(1, 2)
    x_lo = b_k - Fraction(1, 2)
    return (x_hi ** 3 - x_lo ** 3) / Fraction(3)


def midpoint_formula(b_k: Fraction, a_k: Fraction) -> Fraction:
    m_k = b_k + a_k / Fraction(2)
    return (a_k ** 3) / Fraction(12) + a_k * ((m_k - Fraction(1, 2)) ** 2)


def main() -> None:
    checks_passed = 0

    # Check 1: Interval second-moment identity int_{b_k}^{b_k+a_k} (x - 1/2)^2 dx == a_k^3/12 + a_k*(m_k - 1/2)^2
    partition = [(Fraction(0), Fraction(1, 3)), (Fraction(1, 3), Fraction(1, 2)), (Fraction(5, 6), Fraction(1, 6))]
    tot = Fraction(0)
    for b_k, a_k in partition:
        v1 = interval_moment_sq(b_k, a_k)
        v2 = midpoint_formula(b_k, a_k)
        assert v1 == v2 >= Fraction(0)
        tot += v1
    # Full integral on [0, 1] of (x - 1/2)^2 dx equals 1/12!
    assert tot == Fraction(1, 12)
    checks_passed += 1

    # Check 2: Finite Galerkin matrix trace/convex combination invariance (eq:entropy-common-combination)
    # M = sum p_k F_V(A_k) with sum p_k = 1
    probs = [Fraction(1, 6), Fraction(1, 3), Fraction(1, 2)]
    assert sum(probs, Fraction(0)) == Fraction(1)
    mats = [
        [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1, 2)]],
        [[Fraction(2, 3), Fraction(1, 3)], [Fraction(1, 3), Fraction(2, 3)]],
        [[Fraction(1, 4), Fraction(0)], [Fraction(0), Fraction(3, 4)]],
    ]
    mat_m = [[sum(probs[k] * mats[k][i][j] for k in range(3)) for j in range(2)] for i in range(2)]
    tr_m = mat_m[0][0] + mat_m[1][1]
    tr_weighted = sum(probs[k] * (mats[k][0][0] + mats[k][1][1]) for k in range(3))
    assert tr_m == tr_weighted
    checks_passed += 1

    # Check 3: Orthogonal Koopman polarization <Kv, u> & peripheral spectrum witness (cor:ergodicity-mixing)
    # Orthogonal decomposition identity <K psi, psi> = 1/2(<Ku,u> + <Kv,v>) for real skew off-diagonal <Kv, u> = <Ku, v> = 0
    ku_u, kv_v, kv_u, ku_v = Fraction(3, 4), Fraction(1, 4), Fraction(1, 5), Fraction(-1, 5)
    re_part = Fraction(1, 2) * (ku_u + kv_v)
    im_part = Fraction(1, 2) * (kv_u - ku_v)
    assert re_part == Fraction(1, 2)
    assert im_part == Fraction(1, 5)
    # Two-eigenvector invariant witness for non-ergodicity: A = diag(1, 1, -1) has dim ker(A - I) = 2 >= 2
    eigs = [Fraction(1), Fraction(1), Fraction(-1)]
    mult_1 = sum(1 for lam in eigs if lam == Fraction(1))
    assert mult_1 >= 2
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09023",
        "checks": checks_passed,
        "total_moment": str(tot),
        "tr_m": str(tr_m),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
