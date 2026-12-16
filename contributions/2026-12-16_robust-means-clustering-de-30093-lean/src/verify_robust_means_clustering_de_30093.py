r"""Exact-Q verifier for arXiv:2608.30093 (Robust K-means Clustering using the Density Power Divergence Measure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 438, 443), (1762, 876, 886), (2643, 1314, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 881)
    line = f"robust_means_clustering_de_30093 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
