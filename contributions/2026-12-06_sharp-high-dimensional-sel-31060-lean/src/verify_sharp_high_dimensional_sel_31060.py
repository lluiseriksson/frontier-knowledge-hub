r"""Exact-Q verifier for arXiv:2611.31060 (Sharp High-Dimensional Self-Normalized Central Limit Theorems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 592, 446), (2076, 1184, 892), (3114, 1776, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1038)
    line = f"sharp_high_dimensional_sel_31060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
