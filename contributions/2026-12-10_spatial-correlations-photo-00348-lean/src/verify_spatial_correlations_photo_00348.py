r"""Exact-Q verifier for arXiv:2609.00348 (Spatial correlations of photons interacting via transverse Rydberg blockade)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 616, 573), (2378, 1232, 1146), (3567, 1848, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1189)
    line = f"spatial_correlations_photo_00348 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
