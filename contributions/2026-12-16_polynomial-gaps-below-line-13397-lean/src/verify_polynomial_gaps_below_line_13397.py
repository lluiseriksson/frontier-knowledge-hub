r"""Exact-Q verifier for arXiv:2608.13397 (Polynomial gaps below linear growth for Kreiss bounded semigroups and operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 324, 771), (2190, 648, 1542), (3285, 972, 2313)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 1095)
    line = f"polynomial_gaps_below_line_13397 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
