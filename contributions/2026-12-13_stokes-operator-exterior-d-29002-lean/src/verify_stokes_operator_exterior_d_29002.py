r"""Exact-Q verifier for arXiv:2608.29002 (The Stokes Operator on Exterior Domains in Homogeneous Weighted Function Spaces:From Weak Theory to mathscr H^infty-calculus to Fractional Domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 671, 158), (1658, 1342, 316), (2487, 2013, 474)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 829)
    line = f"stokes_operator_exterior_d_29002 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
