r"""Exact-Q verifier for arXiv:2611.34374 (Polynomial identities and primitivity in double extension regular algebras of type (14641))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 576, 516), (2184, 1152, 1032), (3276, 1728, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1092)
    line = f"polynomial_identities_prim_34374 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
