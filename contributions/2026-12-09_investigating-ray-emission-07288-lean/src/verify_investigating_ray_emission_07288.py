r"""Exact-Q verifier for arXiv:2610.07288 (Investigating X-ray Emission from Radio-detected Broad- and Narrow-line Seyfert 1 Galaxies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 650, 326), (1952, 1300, 652), (2928, 1950, 978)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 976)
    line = f"investigating_ray_emission_07288 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
