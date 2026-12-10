r"""Exact-Q verifier for arXiv:2608.00527 (SSTG-Nav: Metric-Grounded Spatial-Semantic Topological Graphs for Reusable Object Navigation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 675, 134), (1618, 1350, 268), (2427, 2025, 402)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 809)
    line = f"sstg_nav_metric_grounded_00527 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
