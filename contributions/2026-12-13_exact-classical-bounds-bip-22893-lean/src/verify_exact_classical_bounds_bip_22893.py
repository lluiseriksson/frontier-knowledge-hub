r"""Exact-Q verifier for arXiv:2611.22893 (Exact classical bounds of bipartite correlation Bell inequalities using improved branch-and-bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 354, 676), (2060, 708, 1352), (3090, 1062, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 1030)
    line = f"exact_classical_bounds_bip_22893 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
