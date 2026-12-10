"""Exact zero-float verifier for arXiv:2612.09433 (Stuart-Landau SUSY Oscillator)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: eq:drift Cartesian vector field decomposition F(x, y) = (a^2 - r^2)(x, y) + omega(-y, x)
    # Rotational term omega(-y, x) is strictly orthogonal to (x, y) and divergence-free
    a = Fraction(3, 2)
    omega = Fraction(5, 3)
    for x, y in [(Fraction(1, 2), Fraction(-3, 4)), (Fraction(2, 1), Fraction(1, 3))]:
        r2 = x * x + y * y
        Fx = (a * a - r2) * x + omega * (-y)
        Fy = (a * a - r2) * y + omega * x
        dot_rF = x * Fx + y * Fy
        assert dot_rF == (a * a - r2) * r2
        # Orthogonality with rotational curl (-y, x):
        assert x * (-y) + y * x == 0
    checks += 1

    # Check 2: eq:U Mexican-hat potential U(r) = r^4/4 - a^2 r^2 / 2 completion of squares:
    # 4 * U(r) + a^4 = (r^2 - a^2)^2 >= 0, minimum at r^2 = a^2 where U_min = -a^4 / 4
    U_min = -(a ** 4) / 4
    for r2 in [Fraction(0), Fraction(1), a * a, Fraction(4), Fraction(9, 2)]:
        U_r = (r2 * r2) / 4 - (a * a * r2) / 2
        assert 4 * (U_r - U_min) == (r2 - a * a) ** 2
        assert U_r >= U_min
    checks += 1

    # Check 3: Radial drift sign & limit cycle stability dr/dt = (a^2 - r^2) r
    assert (a * a - Fraction(1)) * Fraction(1) > 0  # r < a expands
    assert (a * a - Fraction(4)) * Fraction(2) < 0  # r > a contracts
    assert (a * a - a * a) * a == 0  # r = a fixed limit cycle
    checks += 1

    payload = {
        "dot_rF_0": str((a * a - Fraction(13, 16)) * Fraction(13, 16)),
        "U_min": str(U_min),
        "r2_4_gap": str(Fraction(4 * 4, 4) - (a * a * 4) / 2 - U_min),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
