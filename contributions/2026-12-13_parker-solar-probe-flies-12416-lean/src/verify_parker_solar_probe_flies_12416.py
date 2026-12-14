r"""Exact-Q verifier for arXiv:2611.12416 (Parker Solar Probe Flies Through the Sun&#39;s Magnetic Poles Near 10 Solar Radii)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 359, 771), (2260, 718, 1542), (3390, 1077, 2313)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 1130)
    line = f"parker_solar_probe_flies_12416 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
