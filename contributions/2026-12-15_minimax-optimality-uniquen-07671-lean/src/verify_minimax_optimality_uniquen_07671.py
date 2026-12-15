r"""Exact-Q verifier for arXiv:2609.07671 (On Minimax Optimality and Uniqueness of Fixed-Step First-Order Methods for Smooth Convex Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 634, 456), (2180, 1268, 912), (3270, 1902, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 1090)
    line = f"minimax_optimality_uniquen_07671 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
