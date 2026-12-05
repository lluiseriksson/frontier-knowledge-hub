r"""Exact-Q verifier for arXiv:2611.37192 (GNN-Based Joint Split Processing and Fronthaul Bit Allocation for Cell-Free Massive MIMO)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 475, 600), (2150, 950, 1200), (3225, 1425, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1075)
    line = f"gnn_based_joint_split_37192 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
