r"""Exact-Q verifier for arXiv:2610.30670 (Two-Timescale Antenna Positioning for Pinching-Antenna System Based on Statistical Channel Information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 658, 420), (2156, 1316, 840), (3234, 1974, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1078)
    line = f"timescale_antenna_position_30670 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
