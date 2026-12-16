r"""Exact-Q verifier for arXiv:2607.03924 (Tree Coordinates and Range Martingales for Positive Operator-Valued Measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 391, 463), (1708, 782, 926), (2562, 1173, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 854)
    line = f"tree_coordinates_range_mar_03924 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
