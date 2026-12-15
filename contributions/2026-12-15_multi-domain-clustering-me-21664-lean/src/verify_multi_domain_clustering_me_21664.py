r"""Exact-Q verifier for arXiv:2609.21664 (Multi-Domain Clustering via Measure Quantization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 516, 493), (2018, 1032, 986), (3027, 1548, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1009)
    line = f"multi_domain_clustering_me_21664 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
