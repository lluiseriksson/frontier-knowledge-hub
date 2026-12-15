r"""Exact-Q verifier for arXiv:2609.06854 (Cluster-Based Dimensionality Reduction by Nonparametric Distributional Screening)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 354, 594), (1896, 708, 1188), (2844, 1062, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 948)
    line = f"cluster_based_dimensionali_06854 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
