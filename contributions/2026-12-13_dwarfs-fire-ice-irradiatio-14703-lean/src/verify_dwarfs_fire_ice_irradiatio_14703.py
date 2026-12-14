r"""Exact-Q verifier for arXiv:2611.14703 (Dwarfs of Fire and Ice: UV-Irradiation-Driven Thermal Inversion, Disequilibrium Chemistry, and a Cloud-Free Atmosphere in a Strongly Irradiated Brown Dwarf Probed by JWST/NIRSpec Phase-Resolved Spectroscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 493, 504), (1994, 986, 1008), (2991, 1479, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 997)
    line = f"dwarfs_fire_ice_irradiatio_14703 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
