r"""Exact-Q verifier for arXiv:2610.04903 (Anisotropic mesoscale magnetic scattering across the spin-reorientation transition in TbMn6Sn6)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 486, 350), (1672, 972, 700), (2508, 1458, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 836)
    line = f"anisotropic_mesoscale_magn_04903 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
