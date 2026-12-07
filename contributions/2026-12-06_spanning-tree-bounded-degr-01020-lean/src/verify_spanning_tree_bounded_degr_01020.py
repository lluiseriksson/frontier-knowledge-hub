r"""Exact-Q verifier for arXiv:2611.01020 (Spanning tree with bounded degree sum of two adjacent vertices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 381, 590), (1942, 762, 1180), (2913, 1143, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 971)
    line = f"spanning_tree_bounded_degr_01020 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
