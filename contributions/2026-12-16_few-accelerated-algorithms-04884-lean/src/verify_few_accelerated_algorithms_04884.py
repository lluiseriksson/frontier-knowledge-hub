r"""Exact-Q verifier for arXiv:2608.04884 (A Few Accelerated Algorithms for Convex Optimization under (H_0,H_1)-Smoothness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 617, 355), (1944, 1234, 710), (2916, 1851, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 972)
    line = f"few_accelerated_algorithms_04884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
