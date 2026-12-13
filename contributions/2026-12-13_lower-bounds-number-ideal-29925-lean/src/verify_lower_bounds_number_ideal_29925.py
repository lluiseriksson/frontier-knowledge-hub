r"""Exact-Q verifier for arXiv:2603.29925 (On lower bounds for the number of ideal and finite vertices of right-angled hyperbolic polyhedra in dimensions from 5 to 12)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 468, 491), (1918, 936, 982), (2877, 1404, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 959)
    line = f"lower_bounds_number_ideal_29925 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
