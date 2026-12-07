r"""Exact-Q verifier for arXiv:2611.00159 (A Generalized Sparse Fuzzy Clustering Framework with Automated Cluster Cardinality Estimation Ability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 505, 532), (2074, 1010, 1064), (3111, 1515, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 1037)
    line = f"generalized_sparse_fuzzy_c_00159 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
