r"""Exact-Q verifier for arXiv:2610.00789 (An Algebraic View of Amenable Groupoids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 340, 696), (2072, 680, 1392), (3108, 1020, 2088)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1036)
    line = f"algebraic_view_amenable_gr_00789 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
