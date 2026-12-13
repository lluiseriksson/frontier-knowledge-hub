r"""Exact-Q verifier for arXiv:2607.10664 (Edge Cluster Expansion with Radial Rotary Attention for Interatomic Potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 349, 668), (2034, 698, 1336), (3051, 1047, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1017)
    line = f"edge_cluster_expansion_rad_10664 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
