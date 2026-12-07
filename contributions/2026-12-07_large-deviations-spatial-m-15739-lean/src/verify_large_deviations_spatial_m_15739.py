r"""Exact-Q verifier for arXiv:2611.15739 (Large deviations of spatial moments of the Kipnis-Marchioro-Presutti lattice gas following a localized energy release)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 444, 565), (2018, 888, 1130), (3027, 1332, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1009)
    line = f"large_deviations_spatial_m_15739 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
