"""Exact-Q verifier for arXiv:2612.10982 (Gaia DR4 bivariate Mahalanobis quadratic form)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_gaia_pm(dx: Fraction, dy: Fraction, sx: Fraction, sy: Fraction, rho: Fraction) -> dict[str, str]:
    assert sx > 0 and sy > 0 and Fraction(-1, 1) < rho < Fraction(1, 1)
    ux, uy = dx / sx, dy / sy
    one_m_r2 = 1 - rho * rho
    assert one_m_r2 > 0
    quad = ux * ux - 2 * rho * ux * uy + uy * uy
    # Exact Schur completion: quad = (ux - rho*uy)^2 + (1 - rho^2)*uy^2 >= 0
    schur = (ux - rho * uy) ** 2 + one_m_r2 * (uy ** 2)
    assert quad == schur and quad >= 0
    mahal_sq = quad / one_m_r2
    assert (mahal_sq == 0) == (dx == 0 and dy == 0)
    return {"mahal_sq": str(mahal_sq), "one_m_r2": str(one_m_r2), "ux": str(ux)}


def main() -> None:
    cases = [
        (Fraction(3, 10), Fraction(2, 5), Fraction(1, 5), Fraction(1, 5), Fraction(1, 2)),
        (Fraction(0, 1), Fraction(0, 1), Fraction(1, 4), Fraction(1, 3), Fraction(-3, 5)),
        (Fraction(-1, 2), Fraction(1, 4), Fraction(1, 2), Fraction(1, 2), Fraction(3, 4)),
    ]
    out = [check_gaia_pm(*c) for c in cases]
    assert out[0]["mahal_sq"] == "13/3" and out[1]["mahal_sq"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
