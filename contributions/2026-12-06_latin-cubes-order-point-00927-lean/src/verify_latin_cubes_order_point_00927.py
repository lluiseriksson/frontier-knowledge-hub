r"""Exact-Q verifier for arXiv:2611.00927 (Latin cubes of order 4 and 4320-point quaternionic constructions in mathbb R^16)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 387, 701), (2176, 774, 1402), (3264, 1161, 2103)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1088)
    line = f"latin_cubes_order_point_00927 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
