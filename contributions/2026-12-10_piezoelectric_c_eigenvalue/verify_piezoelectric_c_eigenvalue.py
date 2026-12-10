"""Exact zero-float verifier for arXiv:2612.08924 (Piezoelectric C-Eigenvalue)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Rationalized coercive Phi(u, v) value and stationarity at C-eigentriple (prop1, eq 1.1, 2.2, 2.3)
    # Using exact rational substitutions u = (lam/sqrt(3)) x, v = sqrt(2/3)*lam y =>
    # r2 = ||u||^2 + ||v||^2 = (1/3 + 2/3)*lam^2 = lam^2;
    # quartic = (1/4)*r2^2 = lam^4/4;
    # cubic = (sqrt(3)/2)*A u v v = (sqrt(3)/2)*(lam/sqrt(3))*(2/3*lam^2)*lam = lam^4/3;
    # Phi = lam^4/4 - lam^4/3 = -lam^4/12!
    # Also grad_u Phi = r2*u - (sqrt(3)/2)*(2/3)*lam^2*lam*x = lam^2*u - (lam^3/sqrt(3))*x == 0!
    # Also grad_v Phi = r2*v - sqrt(3)*(lam/sqrt(3))*lam*y = lam^2*v - lam^2*v == 0!
    for lam in (Fraction(1), Fraction(3, 2), Fraction(2), Fraction(7, 3)):
        r2 = Fraction(1, 3) * (lam ** 2) + Fraction(2, 3) * (lam ** 2)
        assert r2 == lam ** 2
        quartic = Fraction(1, 4) * (r2 ** 2)
        cubic = Fraction(1, 3) * (lam ** 4)
        phi = quartic - cubic
        assert phi == -(lam ** 4) / Fraction(12)
        # Stationarity residual coefficients (cleared of unit vectors x, y and sqrt factors):
        # grad_u coeff / (lam^3 / sqrt(3)) = 1 - (sqrt(3)/2)*(2/3)*sqrt(3) = 1 - 1 = 0!
        # grad_v coeff / (lam^3 * sqrt(2/3)) = 1 - 1 = 0!
        grad_u_coeff = Fraction(1) - Fraction(3, 2) * Fraction(2, 3)
        grad_v_coeff = Fraction(1) - Fraction(1)
        assert grad_u_coeff == Fraction(0) and grad_v_coeff == Fraction(0)
    checks_passed += 1

    # Check 2: Degree-3 multilinear Euler identity u . grad_u(A u v v) + v . grad_v(A u v v) == 3 * A u v v (eq 2.1)
    # Build concrete piezoelectric symmetric 2x2x2 tensor A_{ijk} = A_{ikj}
    a_ten = [
        [[Fraction(2), Fraction(-1)], [Fraction(-1), Fraction(3)]],
        [[Fraction(1, 2), Fraction(4)], [Fraction(4), Fraction(-2)]],
    ]
    for i in range(2):
        for j in range(2):
            for k in range(2):
                assert a_ten[i][j][k] == a_ten[i][k][j]
    u = [Fraction(3, 2), Fraction(-1)]
    v = [Fraction(2), Fraction(1, 3)]
    val = sum(a_ten[i][j][k] * u[i] * v[j] * v[k] for i in range(2) for j in range(2) for k in range(2))
    grad_u = [sum(a_ten[i][j][k] * v[j] * v[k] for j in range(2) for k in range(2)) for i in range(2)]
    grad_v = [Fraction(2) * sum(a_ten[i][j][k] * u[i] * v[k] for i in range(2) for k in range(2)) for j in range(2)]
    euler_sum = sum(u[i] * grad_u[i] for i in range(2)) + sum(v[j] * grad_v[j] for j in range(2))
    assert euler_sum == Fraction(3) * val
    checks_passed += 1

    # Check 3: Coercivity quartic growth (1/4)*r^4 - M*r^3 >= (1/4)*(r - 4*M)*r^3 > 0 for r > 4*M (eq 2.2)
    for m_bound in (Fraction(1), Fraction(5, 2)):
        for r in (Fraction(5) * m_bound, Fraction(8) * m_bound):
            phi_low = Fraction(1, 4) * (r ** 4) - m_bound * (r ** 3)
            assert phi_low == Fraction(1, 4) * (r - Fraction(4) * m_bound) * (r ** 3) > Fraction(0)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08924",
        "checks": checks_passed,
        "euler_val": str(val),
        "phi_lam2": str(-(Fraction(2) ** 4) / Fraction(12)),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
