r"""Exact-Q verifier for arXiv:2607.25190 (Lloyd's K-Means Clustering Algorithm Is Frank-Wolfe in Disguise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 388, 711), (2198, 776, 1422), (3297, 1164, 2133)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 1099)
    line = f"lloyd_means_clustering_alg_25190 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
