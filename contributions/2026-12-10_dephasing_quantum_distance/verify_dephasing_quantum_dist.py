"""Exact zero-float verifier for arXiv:2612.09354 (Dephasing Records Quantum Distance)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks = 0

    # Check 1: eq:band-model gap lower bound using exact unit-circle Pythagorean rationals (3/5, 4/5) and (5/13, 12/13)
    pts = [
        (Fraction(3, 5), Fraction(4, 5)),
        (Fraction(-3, 5), Fraction(4, 5)),
        (Fraction(-5, 13), Fraction(-12, 13)),
        (Fraction(1, 1), Fraction(0, 1)),
    ]
    lam = Fraction(2, 1)
    for (s1, c1) in pts:
        for (s2, c2) in pts:
            assert s1 ** 2 + c1 ** 2 == 1
            assert s2 ** 2 + c2 ** 2 == 1
            dz = 3 + c1 + c2
            assert dz >= Fraction(1)
            d_sq = (lam * s1) ** 2 + ((1 / lam) * s2) ** 2 + dz ** 2
            assert d_sq >= Fraction(1)
    checks += 1

    # Check 2: eq:LB, eq:kirchhoff symmetric Landauer-Buttiker network: total current == 0 & power >= 0
    voltages = [Fraction(3, 2), Fraction(1, 1), Fraction(1, 4), Fraction(0, 1)]
    T = [
        [Fraction(0), Fraction(1, 2), Fraction(1, 4), Fraction(1, 8)],
        [Fraction(1, 2), Fraction(0), Fraction(3, 8), Fraction(1, 4)],
        [Fraction(1, 4), Fraction(3, 8), Fraction(0), Fraction(1, 2)],
        [Fraction(1, 8), Fraction(1, 4), Fraction(1, 2), Fraction(0)],
    ]
    n = len(voltages)
    currents = [sum(T[i][j] * (voltages[i] - voltages[j]) for j in range(n) if j != i) for i in range(n)]
    assert sum(currents) == Fraction(0)
    power = sum(voltages[i] * currents[i] for i in range(n))
    half_quad = Fraction(1, 2) * sum(T[i][j] * (voltages[i] - voltages[j]) ** 2 for i in range(n) for j in range(n))
    assert power == half_quad >= Fraction(0)
    checks += 1

    # Check 3: eq:network-moment / eq:metric-moment K_ij = (1/2) sum_delta delta_i delta_j T_delta PSD & Cauchy-Schwarz
    bonds = [(1, 0, Fraction(1, 2)), (0, 1, Fraction(1, 3)), (1, 1, Fraction(1, 4)), (-1, 1, Fraction(1, 6))]
    k_xx = Fraction(1, 2) * sum(dx * dx * w for dx, _dy, w in bonds)
    k_yy = Fraction(1, 2) * sum(dy * dy * w for _dx, dy, w in bonds)
    k_xy = Fraction(1, 2) * sum(dx * dy * w for dx, dy, w in bonds)
    assert k_xx >= 0 and k_yy >= 0
    assert k_xx * k_yy - k_xy ** 2 >= 0
    checks += 1

    payload = {
        "power": str(power),
        "k_xx": str(k_xx),
        "k_det": str(k_xx * k_yy - k_xy ** 2),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
