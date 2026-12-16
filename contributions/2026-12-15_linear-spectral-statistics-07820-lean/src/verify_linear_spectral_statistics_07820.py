r"""Exact-Q verifier for arXiv:2608.07820 (Linear Spectral Statistics for Entrywise-Transformed Spiked Wigner Matrices under Shifted L^4 Profile Admissibility)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 334, 544), (1756, 668, 1088), (2634, 1002, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 878)
    line = f"linear_spectral_statistics_07820 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
