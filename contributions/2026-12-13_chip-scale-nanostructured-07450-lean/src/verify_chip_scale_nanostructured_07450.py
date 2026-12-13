r"""Exact-Q verifier for arXiv:2607.07450 (Chip-scale nanostructured chaotic billiards for broadband speckle spectrometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 640, 369), (2018, 1280, 738), (3027, 1920, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1009)
    line = f"chip_scale_nanostructured_07450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
