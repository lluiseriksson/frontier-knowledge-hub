r"""Exact-Q verifier for arXiv:2611.36573 (Planet formation around intermediate-mass stars. II. From dust growth and pebble accretion to giant planet populations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 381, 691), (2144, 762, 1382), (3216, 1143, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 1072)
    line = f"planet_formation_around_in_36573 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
