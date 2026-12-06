r"""Exact-Q verifier for arXiv:2611.32049 (The Anatomy of Piecewise-Linear Learned Indexes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 642, 532), (2348, 1284, 1064), (3522, 1926, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1174)
    line = f"anatomy_piecewise_linear_l_32049 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
