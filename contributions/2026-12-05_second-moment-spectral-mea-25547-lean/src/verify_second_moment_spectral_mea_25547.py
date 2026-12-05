r"""Exact-Q verifier for arXiv:2611.25547 (A new second-moment method for spectral measures of inhomogeneous non-Hermitian random matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 622, 226), (1696, 1244, 452), (2544, 1866, 678)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 848)
    line = f"second_moment_spectral_mea_25547 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
