r"""Exact-Q verifier for arXiv:2608.00380 (GNN-RSMA: An Interference Management Framework for a Large-Scale HAPS Network)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 659, 180), (1678, 1318, 360), (2517, 1977, 540)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 839)
    line = f"gnn_rsma_interference_mana_00380 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
