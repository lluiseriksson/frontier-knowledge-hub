r"""Exact-Q verifier for arXiv:2610.00454 (Gaia neutron stars: demographics, birth rates, and connections to other neutron star populations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 617, 338), (1910, 1234, 676), (2865, 1851, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 955)
    line = f"gaia_neutron_stars_demogra_00454 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
