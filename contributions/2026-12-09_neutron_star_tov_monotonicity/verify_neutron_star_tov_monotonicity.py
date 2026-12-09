"""Exact-Q verifier for arXiv:2612.10954 (TOV pressure monotonicity & RMF effective nucleon mass)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_tov_eos(g_const: Fraction, eps: Fraction, pres: Fraction, mass: Fraction, r: Fraction, four_pi: Fraction, m_n: Fraction, a_n: Fraction, g_sig: Fraction) -> dict[str, str]:
    assert g_const > 0 and r > 0 and eps > 0 and pres >= 0 and mass >= 0 and four_pi > 0 and a_n > 0
    # Causality / exterior to Schwarzschild horizon: 2*G*m < r
    assert 2 * g_const * mass < r
    num = g_const * (eps + pres) * (mass + four_pi * (r ** 3) * pres)
    den = r * r * (Fraction(1, 1) - (2 * g_const * mass) / r)
    assert num >= 0 and den > 0
    dp_dr = -(num / den)
    assert dp_dr <= 0
    # RMF effective nucleon mass m_N^* = m_N - s + (1/2) * a_N * s^2 >= m_N - 1/(2*a_N)
    m_star = m_n - g_sig + Fraction(1, 2) * a_n * (g_sig * g_sig)
    floor_m = m_n - Fraction(1, 2) / a_n
    assert m_star - floor_m == (a_n * g_sig - 1) ** 2 / (2 * a_n) >= 0
    return {"dp_dr": str(dp_dr), "m_star": str(m_star), "margin": str(m_star - floor_m)}


def main() -> None:
    cases = [
        (Fraction(1, 10), Fraction(2, 1), Fraction(1, 2), Fraction(3, 1), Fraction(2, 1), Fraction(12, 1), Fraction(10, 1), Fraction(1, 2), Fraction(2, 1)),
        (Fraction(1, 5), Fraction(3, 2), Fraction(0, 1), Fraction(2, 1), Fraction(5, 1), Fraction(12, 1), Fraction(9, 1), Fraction(1, 1), Fraction(1, 1)),
        (Fraction(1, 8), Fraction(4, 1), Fraction(1, 1), Fraction(1, 1), Fraction(3, 1), Fraction(12, 1), Fraction(10, 1), Fraction(1, 4), Fraction(2, 1)),
    ]
    out = [check_tov_eos(*c) for c in cases]
    assert out[1]["margin"] == "0" and out[0]["margin"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
