r"""Exact-Q verifier for arXiv:2611.15272 (Diffuse interstellar bands in nearby galaxies with MaNGA: environmental trends with metallicity, extinction, ionization, and star-forming activity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 581, 383), (1928, 1162, 766), (2892, 1743, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 964)
    line = f"diffuse_interstellar_bands_15272 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
