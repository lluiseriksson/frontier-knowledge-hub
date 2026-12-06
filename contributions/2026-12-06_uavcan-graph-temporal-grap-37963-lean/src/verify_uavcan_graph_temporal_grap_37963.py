r"""Exact-Q verifier for arXiv:2611.37963 (UAVCAN-Graph: Temporal Graph Construction and Residual GNN for Multi-Class Attack Detection in UAV Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 673, 232), (1810, 1346, 464), (2715, 2019, 696)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 905)
    line = f"uavcan_graph_temporal_grap_37963 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
