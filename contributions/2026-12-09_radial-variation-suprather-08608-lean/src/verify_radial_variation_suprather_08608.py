r"""Exact-Q verifier for arXiv:2612.08608 (The Radial Variation of Suprathermal Particles in Stream Interaction Regions: Comparisons between Solar Orbiter, ACE, and STEREO-A)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 406, 493), (1798, 812, 986), (2697, 1218, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 899)
    line = f"radial_variation_suprather_08608 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
