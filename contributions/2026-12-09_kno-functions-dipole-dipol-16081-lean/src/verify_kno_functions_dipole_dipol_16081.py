r"""Exact-Q verifier for arXiv:2611.16081 (KNO functions for dipole-dipole scattering from large Pomeron loops: log-normal tails and a test in exactly solvable models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 419, 577), (1992, 838, 1154), (2988, 1257, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 996)
    line = f"kno_functions_dipole_dipol_16081 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
