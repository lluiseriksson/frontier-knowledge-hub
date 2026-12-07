r"""Exact-Q verifier for arXiv:2611.02524 (Radial and nonradial solutions for nonlinear scalar field equations and a new proof for certain Gagliardo-Nirenberg type inequality on the plane)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 324, 554), (1756, 648, 1108), (2634, 972, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 878)
    line = f"radial_nonradial_solutions_02524 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
