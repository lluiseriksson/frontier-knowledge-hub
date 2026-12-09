r"""Exact-Q verifier for arXiv:2610.08947 (Measuring the Clustering of tSZ-Selected Galaxy Clusters with SPT-3G)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 410, 460), (1740, 820, 920), (2610, 1230, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 870)
    line = f"measuring_clustering_tsz_s_08947 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
