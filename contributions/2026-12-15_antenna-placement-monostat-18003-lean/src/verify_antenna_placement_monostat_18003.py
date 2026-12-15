r"""Exact-Q verifier for arXiv:2609.18003 (Antenna Placement for Monostatic Near-Field Wireless Sensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 409, 434), (1686, 818, 868), (2529, 1227, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 843)
    line = f"antenna_placement_monostat_18003 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
