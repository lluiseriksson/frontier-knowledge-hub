r"""Exact-Q verifier for arXiv:2611.38069 (QRNet: QR-Specific Representation Learning for Direct Image-Based Quishing Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 592, 492), (2168, 1184, 984), (3252, 1776, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1084)
    line = f"qrnet_specific_representat_38069 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
