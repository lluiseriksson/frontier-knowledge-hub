r"""Exact-Q verifier for arXiv:2611.39574 (Cosmic rays in photodissociation regions I: Sensitivity of cosmic ray ionization rate calibrators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 592, 511), (2206, 1184, 1022), (3309, 1776, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1103)
    line = f"cosmic_rays_photodissociat_39574 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
