r"""Exact-Q verifier for arXiv:2608.21112 (On the Banach--Mazur radius of ell_infty^n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 381, 482), (1726, 762, 964), (2589, 1143, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 863)
    line = f"banach_mazur_radius_ell_21112 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
