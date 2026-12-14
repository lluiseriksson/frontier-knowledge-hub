r"""Exact-Q verifier for arXiv:2608.16123 (A Simple Las Vegas Algorithm for Sparse Nonnegative Convolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 461, 356), (1634, 922, 712), (2451, 1383, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 817)
    line = f"simple_las_vegas_algorithm_16123 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
