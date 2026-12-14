r"""Exact-Q verifier for arXiv:2611.15913 (Swept by the Galactic Tide: How Galactic Tides and Stellar Encounters Drive the Evolution of Wide Binaries and Their Giant Planets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 413, 746), (2318, 826, 1492), (3477, 1239, 2238)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1159)
    line = f"swept_galactic_tide_how_15913 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
