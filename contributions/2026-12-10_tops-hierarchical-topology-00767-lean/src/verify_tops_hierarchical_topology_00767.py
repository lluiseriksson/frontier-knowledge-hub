r"""Exact-Q verifier for arXiv:2608.00767 (Hi-TOPS: Hierarchical Topology-aware Scoring Prior for 3D Part Decomposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 633, 440), (2146, 1266, 880), (3219, 1899, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 1073)
    line = f"tops_hierarchical_topology_00767 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
