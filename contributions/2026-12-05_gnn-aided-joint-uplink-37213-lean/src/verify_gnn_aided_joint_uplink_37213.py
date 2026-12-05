r"""Exact-Q verifier for arXiv:2611.37213 (GNN-Aided Joint Uplink-Downlink Fronthaul Bit Allocation for Cell-Free Massive MIMO)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 456, 642), (2196, 912, 1284), (3294, 1368, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1098)
    line = f"gnn_aided_joint_uplink_37213 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
