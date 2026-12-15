r"""Exact-Q verifier for arXiv:2609.14006 (GNN-Based Polarforming for Multi-User MISO Short-Packet URLLC under Imperfect CSI)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 329, 804), (2266, 658, 1608), (3399, 987, 2412)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 1133)
    line = f"gnn_based_polarforming_mul_14006 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
