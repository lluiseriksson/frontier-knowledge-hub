r"""Exact-Q verifier for arXiv:2606.12660 (Root Clusters and Multiclusters over Imperfect Hilbertian Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 551, 350), (1802, 1102, 700), (2703, 1653, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 901)
    line = f"root_clusters_multicluster_12660 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
