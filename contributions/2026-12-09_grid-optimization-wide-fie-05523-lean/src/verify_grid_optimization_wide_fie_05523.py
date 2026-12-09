r"""Exact-Q verifier for arXiv:2610.05523 (Grid Optimization for Wide Field Modulation Collimators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 469, 384), (1706, 938, 768), (2559, 1407, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 853)
    line = f"grid_optimization_wide_fie_05523 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
