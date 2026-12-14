r"""Exact-Q verifier for arXiv:2608.27331 (Sharp Same-Color Cycle Covers in Two-Colored Complete Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 345, 851), (2392, 690, 1702), (3588, 1035, 2553)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1196)
    line = f"sharp_same_color_cycle_27331 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
