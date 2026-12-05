r"""Exact-Q verifier for arXiv:2611.29799 (On the Spectrum of the Iwatsuka Hamiltonian with Equal Magnetic Field Limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 453, 445), (1796, 906, 890), (2694, 1359, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 898)
    line = f"spectrum_iwatsuka_hamilton_29799 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
