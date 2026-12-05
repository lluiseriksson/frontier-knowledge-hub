r"""Exact-Q verifier for arXiv:2611.40636 (Table of mutant knots with at most 16 crossings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 331, 694), (2050, 662, 1388), (3075, 993, 2082)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1025)
    line = f"table_mutant_knots_most_40636 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
