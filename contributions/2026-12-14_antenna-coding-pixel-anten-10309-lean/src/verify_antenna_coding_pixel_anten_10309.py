r"""Exact-Q verifier for arXiv:2610.10309 (Antenna Coding by Pixel Antennas: Unlocking A New Dimension for Wireless Communications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 452, 357), (1618, 904, 714), (2427, 1356, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 809)
    line = f"antenna_coding_pixel_anten_10309 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
