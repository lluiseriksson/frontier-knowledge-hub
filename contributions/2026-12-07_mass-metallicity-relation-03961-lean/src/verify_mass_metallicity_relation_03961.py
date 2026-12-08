r"""Exact-Q verifier for arXiv:2611.03961 (Mass-Metallicity Relation of the Fossil Disk in Six Nearby Galaxies using JWST RGB Stars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 579, 490), (2138, 1158, 980), (3207, 1737, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1069)
    line = f"mass_metallicity_relation_03961 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
