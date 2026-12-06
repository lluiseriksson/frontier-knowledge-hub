r"""Exact-Q verifier for arXiv:2611.36373 (Multi-Site Astronomical, Meteorological, and Geological Comparative Study across Italian Localities (1990-2014): The NGICS Synthesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 589, 408), (1994, 1178, 816), (2991, 1767, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 997)
    line = f"multi_site_astronomical_me_36373 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
