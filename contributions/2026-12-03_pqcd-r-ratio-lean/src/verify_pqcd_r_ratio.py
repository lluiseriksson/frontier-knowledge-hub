#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.02650 (Perturbative QCD R(s) below open charm)."""
import hashlib
from fractions import Fraction

def main() -> None:
    nc = Fraction(3, 1)
    q_u, q_d, q_s, q_c = Fraction(2, 3), Fraction(-1, 3), Fraction(-1, 3), Fraction(2, 3)
    r_uds_0 = nc * (q_u ** 2 + q_d ** 2 + q_s ** 2)
    r_udsc_0 = nc * (q_u ** 2 + q_d ** 2 + q_s ** 2 + q_c ** 2)
    assert r_uds_0 == Fraction(2, 1)
    assert r_udsc_0 == Fraction(10, 3)
    assert r_udsc_0 / r_uds_0 == Fraction(5, 3)
    # Perturbative factor 1 + a + c2*a^2 with a = alpha_s/pi and c2 = 1.63982 (approx 163982/100000)
    c2 = Fraction(163982, 100000)
    prev = Fraction(0, 1)
    for k in range(1, 15):
        a = Fraction(k, 100)
        val = r_uds_0 * (1 + a + c2 * a * a)
        assert val > prev
        prev = val
    r_at_01 = r_uds_0 * (1 + Fraction(1, 10) + c2 * Fraction(1, 100))
    lines = [
        f"R_uds_0={r_uds_0} R_udsc_0={r_udsc_0} step_ratio={r_udsc_0 / r_uds_0}",
        f"R_uds(a=0.1)={r_at_01}",
    ]
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
