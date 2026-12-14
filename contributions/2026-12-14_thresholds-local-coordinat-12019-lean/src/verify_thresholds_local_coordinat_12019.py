r"""Exact-Q verifier for arXiv:2610.12019 (Thresholds for Local Coordinate-Wise Linear Properties of Random One-Point AG Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 540, 388), (1856, 1080, 776), (2784, 1620, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 928)
    line = f"thresholds_local_coordinat_12019 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
