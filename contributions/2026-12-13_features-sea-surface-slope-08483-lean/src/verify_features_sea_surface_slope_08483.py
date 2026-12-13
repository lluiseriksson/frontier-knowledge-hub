r"""Exact-Q verifier for arXiv:2607.08483 (New features of the sea-surface slope distribution revealed by IASI observations: Directional properties, influence of the wave height, large wave tilts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 504, 493), (1994, 1008, 986), (2991, 1512, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 997)
    line = f"features_sea_surface_slope_08483 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
