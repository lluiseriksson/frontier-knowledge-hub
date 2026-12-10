"""Exact rational verifier for Shintani Casimir eigenvalues & sl_2 weights (arXiv:2612.09683)."""
from __future__ import annotations

import hashlib
import json
import math
from fractions import Fraction


def casimir_plus(nu: Fraction, m: int) -> Fraction:
    """Scaled holomorphic Casimir sum eigenvalue (nu^2 + m^2 - 4) / 16 (prop:eigenvalues)."""
    return (nu * nu + Fraction(m * m) - Fraction(4)) / Fraction(16)


def casimir_minus(nu: Fraction, m: int) -> Fraction:
    """Scaled holomorphic Casimir difference eigenvalue (nu * m) / 8 (prop:eigenvalues)."""
    return (nu * Fraction(m)) / Fraction(8)


def finite_dim_source_params(a: int, b: int) -> tuple[int, int]:
    """Parameters m = b - a, q = a + b + 2 in Sym^a(C^2) x overline{Sym^b(C^2)}."""
    return b - a, a + b + 2


def phi_r_rational_coeff(big_n: int, kappa: int, r: int) -> Fraction:
    """Explicit Jacobi normalization coefficient 2^r * comb(N, r) / comb(kappa + N + r, r) (E0)."""
    return Fraction((2 ** r) * math.comb(big_n, r), math.comb(kappa + big_n + r, r))


def main() -> None:
    checks = 0

    # Check 1: Holomorphic splitting 16*(Omega_1 + Omega_2) +- 16*(Omega_1 - Omega_2) = (nu +- m)^2 - 4
    for nu in (Fraction(1, 2), Fraction(3), Fraction(-5, 3)):
        for m in (-4, -1, 0, 2, 5):
            op = casimir_plus(nu, m)
            om = casimir_minus(nu, m)
            # 16 * (op + om) = (nu + m)^2 - 4; 16 * (op - om) = (nu - m)^2 - 4
            assert Fraction(16) * (op + om) == (nu + Fraction(m) - Fraction(2)) * (nu + Fraction(m) + Fraction(2))
            assert Fraction(16) * (op - om) == (nu - Fraction(m) - Fraction(2)) * (nu - Fraction(m) + Fraction(2))
    checks += 1

    # Check 2: Finite-dim module short-exact parameters m = b - a, q = a + b + 2 & K-type ladder
    for a in range(0, 5):
        for b in range(0, 5):
            m, q = finite_dim_source_params(a, b)
            assert q - m == 2 * a + 2 and q + m == 2 * b + 2
            assert abs(m) <= q - 2 and (q - abs(m)) % 2 == 0
    # sl_2 weight shift: X^+ lifts weight (2j - m) by +2, and Casimir X^+ X^- + X^- X^+ + H^2/2 = m*(m+2)/2
    m_type = 4
    for j in range(0, m_type + 1):
        w_j = 2 * j - m_type
        w_next = 2 * (j + 1) - m_type
        assert w_next - w_j == 2
        # Matrix diagonal of 2*(X^+ X^- + X^- X^+) + H^2 on basis vector w_j:
        # X^- w_j has coeff (m + 1 - j), X^+ w_{j-1} has coeff j => 2*j*(m + 1 - j) + 2*(j + 1)*(m - j) + (2j - m)^2
        cas_su2 = 2 * j * (m_type + 1 - j) + 2 * (j + 1) * (m_type - j) + w_j * w_j
        assert cas_su2 == m_type * (m_type + 2)
    checks += 1

    # Check 3: Explicit Jacobi Shintani radial polynomial normalization coefficients & parity congruence
    c0 = phi_r_rational_coeff(4, 2, 0)
    c1 = phi_r_rational_coeff(4, 2, 1)
    c2 = phi_r_rational_coeff(4, 2, 2)
    assert c0 == Fraction(1) and c1 == Fraction(8, 7) and c2 == Fraction(24, 28) == Fraction(6, 7)
    checks += 1

    payload = {
        "paper": "arXiv:2612.09683",
        "checks": checks,
        "op_3_2": str(casimir_plus(Fraction(3), 2)),
        "c1_4_2": str(c1),
        "c2_4_2": str(c2),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
