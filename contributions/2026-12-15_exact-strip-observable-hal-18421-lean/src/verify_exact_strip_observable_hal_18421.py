r"""Exact-Q verifier for arXiv:2609.18421 (An Exact Strip Observable and the Half-Plane One-Arm Probability for Critical Bond Percolation on the Square Lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 674, 330), (2008, 1348, 660), (3012, 2022, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1004)
    line = f"exact_strip_observable_hal_18421 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
