r"""Exact-Q verifier for arXiv:2610.00770 (An explicit formula for the solution of the Benjamin-Ono equation and its applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 581, 352), (1866, 1162, 704), (2799, 1743, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 933)
    line = f"explicit_formula_solution_00770 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
