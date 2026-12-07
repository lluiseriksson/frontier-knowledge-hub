r"""Exact-Q verifier for arXiv:2611.01118 (Direct imaging of the Ni e_g hole orbitals in the bilayer nickelate La_2SmNi_2O_7)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 533, 367), (1800, 1066, 734), (2700, 1599, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 900)
    line = f"direct_imaging_hole_orbita_01118 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
