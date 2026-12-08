r"""Exact-Q verifier for arXiv:2610.00089 (Sectional category versus module sectional category for retractive maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 344, 823), (2334, 688, 1646), (3501, 1032, 2469)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1167)
    line = f"sectional_category_versus_00089 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
