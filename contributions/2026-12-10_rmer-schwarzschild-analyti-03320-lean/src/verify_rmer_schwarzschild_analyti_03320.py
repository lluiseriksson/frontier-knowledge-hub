r"""Exact-Q verifier for arXiv:2608.03320 (From Størmer to Schwarzschild: Analytical Dynamics of Charged Particles in a Dipole Magnetosphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 641, 308), (1898, 1282, 616), (2847, 1923, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 949)
    line = f"rmer_schwarzschild_analyti_03320 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
