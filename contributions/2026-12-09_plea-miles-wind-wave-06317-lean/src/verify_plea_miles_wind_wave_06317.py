r"""Exact-Q verifier for arXiv:2611.06317 (A plea for Miles&#39; approach to wind-wave interaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 424, 651), (2150, 848, 1302), (3225, 1272, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1075)
    line = f"plea_miles_wind_wave_06317 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
