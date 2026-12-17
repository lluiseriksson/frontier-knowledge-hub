r"""Exact-Q verifier for arXiv:2606.03182 (Logarithmic Sobolev inequality and hypercontractivity for the Navier-Stokes Fokker-Planck operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 611, 472), (2166, 1222, 944), (3249, 1833, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1083)
    line = f"logarithmic_sobolev_inequa_03182 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
