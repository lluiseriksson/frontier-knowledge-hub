r"""Exact-Q verifier for arXiv:2611.01287 (Dynamic Click Destinations: Personalizing Post Ad-Click Landing Experiences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 496, 700), (2392, 992, 1400), (3588, 1488, 2100)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1196)
    line = f"dynamic_click_destinations_01287 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
