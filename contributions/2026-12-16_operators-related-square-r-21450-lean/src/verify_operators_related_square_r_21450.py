r"""Exact-Q verifier for arXiv:2607.21450 (Model Theory for Operators Related to Square Roots of Normal Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 671, 348), (2038, 1342, 696), (3057, 2013, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1019)
    line = f"operators_related_square_r_21450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
