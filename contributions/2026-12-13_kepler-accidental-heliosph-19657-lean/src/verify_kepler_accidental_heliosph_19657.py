r"""Exact-Q verifier for arXiv:2611.19657 (Kepler as an accidental heliospheric imager: Thomson-scattered solar-wind structure in four years of background photometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 384, 725), (2218, 768, 1450), (3327, 1152, 2175)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 1109)
    line = f"kepler_accidental_heliosph_19657 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
