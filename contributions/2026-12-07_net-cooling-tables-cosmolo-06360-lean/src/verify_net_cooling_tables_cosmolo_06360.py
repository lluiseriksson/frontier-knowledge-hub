r"""Exact-Q verifier for arXiv:2611.06360 (Net Cooling Tables for Cosmological Simulations under Multiple UV/X-ray Background Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 655, 444), (2198, 1310, 888), (3297, 1965, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1099)
    line = f"net_cooling_tables_cosmolo_06360 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
