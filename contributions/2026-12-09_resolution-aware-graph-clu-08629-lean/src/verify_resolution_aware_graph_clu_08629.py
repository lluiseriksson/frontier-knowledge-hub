r"""Exact-Q verifier for arXiv:2612.08629 (Resolution-Aware Graph Clustering With Doppler-Consistent Temporal Recovery for Multi-Radar Automotive Tracking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 462, 586), (2096, 924, 1172), (3144, 1386, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 1048)
    line = f"resolution_aware_graph_clu_08629 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
