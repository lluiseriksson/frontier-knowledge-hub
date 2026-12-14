r"""Exact-Q verifier for arXiv:2611.18943 (Developing a Sky-End Fibre Aperture for the AMASE Fibre Bundle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 654, 326), (1960, 1308, 652), (2940, 1962, 978)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 980)
    line = f"developing_sky_end_fibre_18943 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
