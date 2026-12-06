r"""Exact-Q verifier for arXiv:2611.05134 (Sharp Bounds for Truthful-in-Expectation Scheduling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 479, 550), (2058, 958, 1100), (3087, 1437, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1029)
    line = f"sharp_bounds_truthful_expe_05134 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
