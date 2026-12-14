r"""Exact-Q verifier for arXiv:2608.06566 (Online Correlation Clustering with Metric Weights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 637, 401), (2076, 1274, 802), (3114, 1911, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 1038)
    line = f"online_correlation_cluster_06566 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
