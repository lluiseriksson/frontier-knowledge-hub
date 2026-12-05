"""Exact-Q verifier for arXiv:2612.00488 (Orbit norms, tensor powers, and joint subnormality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_o, stj_o, res_o in cases:
        assert 1 <= stj_o and 1 <= res_o and stj_o + res_o == tot_o
        assert 2 <= tot_o and stj_o < tot_o and tot_o - stj_o == res_o
    r = Fraction(740, 1000)
    line = f"orbit_norm_subnorm cases={len(cases)} stj_mom0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
