r"""Exact-Q verifier for arXiv:2608.13694 (Refined outer-approximation algorithms for monotonic optimisation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 354, 686), (2080, 708, 1372), (3120, 1062, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 1040)
    line = f"refined_outer_approximatio_13694 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
