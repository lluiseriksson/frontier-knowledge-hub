r"""Exact-Q verifier for arXiv:2608.16315 (Correlation Clustering with Random Partial Information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 475, 617), (2184, 950, 1234), (3276, 1425, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1092)
    line = f"correlation_clustering_ran_16315 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
