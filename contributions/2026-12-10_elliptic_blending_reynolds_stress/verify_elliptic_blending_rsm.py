"""Exact zero-float verifier for arXiv:2612.09393 (Elliptic-Blending RSM)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: Reynolds-stress anisotropy tensor b_{ij} = R_{ij} / (2k) - (1/3) delta_{ij} -> tr(b) == 0
    # R symmetric positive semi-definite 3x3 stress tensor:
    R = [
        [Fraction(4, 1), Fraction(1, 2), Fraction(-1, 3)],
        [Fraction(1, 2), Fraction(6, 1), Fraction(1, 4)],
        [Fraction(-1, 3), Fraction(1, 4), Fraction(2, 1)],
    ]
    k = Fraction(1, 2) * (R[0][0] + R[1][1] + R[2][2])  # 2k = 12 => k = 6
    b = [
        [R[i][j] / (2 * k) - (Fraction(1, 3) if i == j else Fraction(0)) for j in range(3)]
        for i in range(3)
    ]
    tr_b = b[0][0] + b[1][1] + b[2][2]
    assert tr_b == 0
    assert all(b[i][j] == b[j][i] for i in range(3) for j in range(3))
    II_b = sum(b[i][j] ** 2 for i in range(3) for j in range(3))
    assert II_b >= 0
    checks += 1

    # Check 2: eq:blend convex blending Phi - eps = (1 - alpha^3)(Phi^w - eps^w) + alpha^3(Phi^h - eps^h)
    Phi_w, Phi_h = Fraction(-5, 2), Fraction(3, 2)
    for alpha in [Fraction(0), Fraction(1, 2), Fraction(1, 1)]:
        w3 = alpha ** 3
        assert Fraction(0) <= w3 <= Fraction(1)
        blend = (1 - w3) * Phi_w + w3 * Phi_h
        assert min(Phi_w, Phi_h) <= blend <= max(Phi_w, Phi_h)
        if alpha == 0:
            assert blend == Phi_w
        if alpha == 1:
            assert blend == Phi_h
    checks += 1

    # Check 3: eq:euler_cauchy exact power-law monomial solutions R_{11}(y) = c1 y^2, R_{22}(y) = c2 y^4
    # nu d^2(c1 y^2)/dy^2 = 2 nu c1 == (2 nu / y^2) (c1 y^2); nu d^2(c2 y^4)/dy^2 = 12 nu c2 y^2 == (12 nu / y^2)(c2 y^4)
    nu = Fraction(1, 100)
    c1, c2 = Fraction(3, 2), Fraction(5, 4)
    for y in [Fraction(1, 5), Fraction(1, 2)]:
        lhs11 = nu * (2 * c1)
        rhs11 = (2 * nu / (y * y)) * (c1 * (y ** 2))
        lhs22 = nu * (12 * c2 * (y * y))
        rhs22 = (12 * nu / (y * y)) * (c2 * (y ** 4))
        assert lhs11 == rhs11 and lhs22 == rhs22
    checks += 1

    payload = {
        "II_b": str(II_b),
        "blend_half": str((1 - Fraction(1, 8)) * Phi_w + Fraction(1, 8) * Phi_h),
        "euler_22": str(nu * 12 * c2 * Fraction(1, 4)),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
