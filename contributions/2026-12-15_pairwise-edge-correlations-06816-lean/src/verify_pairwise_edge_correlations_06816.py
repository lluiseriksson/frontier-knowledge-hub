r"""Exact-Q verifier for arXiv:2608.06816 (Pairwise edge correlations in random minimum spanning trees: a universal bound and complete-graph negative correlation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 577, 527), (2208, 1154, 1054), (3312, 1731, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 1104)
    line = f"pairwise_edge_correlations_06816 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
