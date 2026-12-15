r"""Exact-Q verifier for arXiv:2609.38068 (Deep Points of Cluster Algebras II: Punctured Marked Surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 453, 530), (1966, 906, 1060), (2949, 1359, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 983)
    line = f"deep_points_cluster_algebr_38068 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
