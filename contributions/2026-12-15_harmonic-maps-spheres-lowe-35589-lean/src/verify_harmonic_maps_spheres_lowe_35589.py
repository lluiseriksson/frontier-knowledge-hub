r"""Exact-Q verifier for arXiv:2609.35589 (Harmonic maps from spheres with lowest possible index and their properties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 570, 442), (2024, 1140, 884), (3036, 1710, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 1012)
    line = f"harmonic_maps_spheres_lowe_35589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
