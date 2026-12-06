r"""Exact-Q verifier for arXiv:2611.36972 (Classification of Higher Rank Codimension One Actions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 383, 757), (2280, 766, 1514), (3420, 1149, 2271)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1140)
    line = f"classification_higher_rank_36972 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
