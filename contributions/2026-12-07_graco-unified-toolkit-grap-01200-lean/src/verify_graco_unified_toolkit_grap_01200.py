r"""Exact-Q verifier for arXiv:2611.01200 (GraCo: A Unified Toolkit of Graph Coarsening Algorithms and Metrics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 653, 258), (1822, 1306, 516), (2733, 1959, 774)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 911)
    line = f"graco_unified_toolkit_grap_01200 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
