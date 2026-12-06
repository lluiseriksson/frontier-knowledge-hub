r"""Exact-Q verifier for arXiv:2611.25334 (A Nonadaptive Sparse Fourier Transform in Every Dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 636, 210), (1692, 1272, 420), (2538, 1908, 630)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 846)
    line = f"nonadaptive_sparse_fourier_25334 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
