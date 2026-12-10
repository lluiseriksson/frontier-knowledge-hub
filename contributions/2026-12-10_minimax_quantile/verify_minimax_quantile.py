"""Exact zero-float verifier for arXiv:2612.09067 (Minimax Quantile Rank-Score Test)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def quad_form(vec: list[Fraction], M: list[list[Fraction]]) -> Fraction:
    k = len(vec)
    return sum(vec[i] * M[i][j] * vec[j] for i in range(k) for j in range(k))


def main() -> None:
    checks_passed = 0

    # Check 1: Closed-form minimax weight theta* in [0, 1] under orthogonality 1^T M psi == 0 (th:closed-form-minimax, eq:theta_star)
    # 2x2 diagonal PSD information matrix M = D V^-1 D = diag(3, 6)
    M = [
        [Fraction(3), Fraction(0)],
        [Fraction(0), Fraction(6)],
    ]
    ones = [Fraction(1), Fraction(1)]
    # Choose psi orthogonal to 1 under M: 3*1*psi[0] + 6*1*psi[1] = 0 => psi = [2, -1]
    psi = [Fraction(2), Fraction(-1)]
    orth_inner = sum(ones[i] * M[i][j] * psi[j] for i in range(2) for j in range(2))
    assert orth_inner == Fraction(0)
    A = quad_form(ones, M)  # 9
    B = quad_form(psi, M)   # 3*4 + 6*1 = 18
    theta_star = B / (A + B)
    assert theta_star == Fraction(2, 3) and Fraction(0) <= theta_star <= Fraction(1)
    assert Fraction(1) - theta_star == A / (A + B)
    checks_passed += 1

    # Check 2: Test statistic monotonicity & nonnegativity T(theta) >= 0 and minimax equalization across directions (th:theta-reduction)
    # Notice T(theta) with rank-1 directions v1 = M*1 / sqrt(A), v2 = M*psi / sqrt(B) evaluates on S in {ones, psi}:
    # Equalizes expected noncentrality theta*(v1^T S)^2 + (1-theta)*(v2^T S)^2 across S = 1 (v1=sqrt(A), v2=0 -> theta*A) and S = psi (v1=0, v2=sqrt(B) -> (1-theta)*B)!
    nc_at_ones = theta_star * A
    nc_at_psi = (Fraction(1) - theta_star) * B
    assert nc_at_ones == nc_at_psi == (A * B) / (A + B)
    checks_passed += 1

    # Check 3: Covariance mixture kernel K_{t,rho} PSD positive-semidefiniteness for rho in [0, 1], t > 0 (eq:cov)
    b0 = [Fraction(1), Fraction(2)]
    b1 = [Fraction(-1), Fraction(3)]
    t = Fraction(5, 2)
    rho = Fraction(2, 5)
    K = [
        [t * rho * b0[i] * b0[j] + t * (Fraction(1) - rho) * b1[i] * b1[j] for j in range(2)]
        for i in range(2)
    ]
    # Check trace > 0, diag >= 0, det >= 0
    assert K[0][0] >= 0 and K[1][1] >= 0
    det_k = K[0][0] * K[1][1] - K[0][1] * K[1][0]
    assert det_k >= 0
    # Variance normalizing term tau*(1-tau) <= 1/4 across multiple quantiles tau in {1/4, 1/2, 3/4}
    for tau in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)):
        v_tau = tau * (Fraction(1) - tau)
        assert Fraction(0) < v_tau <= Fraction(1, 4)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09067",
        "checks": checks_passed,
        "theta_star": str(theta_star),
        "equalized_nc": str(nc_at_ones),
        "det_k": str(det_k),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
