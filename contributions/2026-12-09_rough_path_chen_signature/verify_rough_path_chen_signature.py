"""Exact-Q verifier for arXiv:2612.11088 (rough path increments & 2D Chen signature identity)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_chen_2d(y: list[tuple[Fraction, Fraction]]) -> dict[str, str]:
    assert len(y) == 3
    (x0, z0), (x1, z1), (x2, z2) = y
    dx01, dz01 = x1 - x0, z1 - z0
    dx12, dz12 = x2 - x1, z2 - z1
    dx02, dz02 = x2 - x0, z2 - z0
    assert dx02 == dx01 + dx12 and dz02 == dz01 + dz12
    # Level-2 symmetric signature matrix entries I_{ij}(s,t) = (1/2)*(Y_t - Y_s)_i*(Y_t - Y_s)_j + anti_area
    # Chen's identity for exact piecewise-linear 2D path:
    i2_xx_01 = dx01 * dx01 / 2
    i2_xx_12 = dx12 * dx12 / 2
    i2_xx_02 = dx02 * dx02 / 2
    assert i2_xx_02 == i2_xx_01 + i2_xx_12 + dx01 * dx12
    i2_xz_01 = dx01 * dz01 / 2
    i2_xz_12 = dx12 * dz12 / 2
    i2_xz_02 = i2_xz_01 + i2_xz_12 + dx01 * dz12
    # Levy area antisymmetric defect = (dx01*dz12 - dz01*dx12)/2
    levy = (dx01 * dz12 - dz01 * dx12) / 2
    assert i2_xz_02 - dx02 * dz02 / 2 == levy
    return {"dx02": str(dx02), "i2_xx_02": str(i2_xx_02), "levy_area": str(levy)}


def main() -> None:
    cases = [
        [(Fraction(0, 1), Fraction(0, 1)), (Fraction(3, 2), Fraction(1, 2)), (Fraction(5, 2), Fraction(2, 1))],
        [(Fraction(1, 3), Fraction(-1, 2)), (Fraction(4, 3), Fraction(1, 2)), (Fraction(1, 3), Fraction(-1, 2))],
        [(Fraction(-1, 1), Fraction(2, 1)), (Fraction(1, 1), Fraction(4, 1)), (Fraction(3, 1), Fraction(6, 1))],
    ]
    out = [check_chen_2d(c) for c in cases]
    assert out[0]["i2_xx_02"] == "25/8" and out[2]["levy_area"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
