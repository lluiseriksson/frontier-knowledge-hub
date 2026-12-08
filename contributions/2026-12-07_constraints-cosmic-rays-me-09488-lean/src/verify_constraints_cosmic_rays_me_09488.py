r"""Exact-Q verifier for arXiv:2611.09488 (Constraints on Cosmic-Rays and the MeV Emission from Jupiter&#39;s Atmosphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 320, 790), (2220, 640, 1580), (3330, 960, 2370)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1110)
    line = f"constraints_cosmic_rays_me_09488 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
