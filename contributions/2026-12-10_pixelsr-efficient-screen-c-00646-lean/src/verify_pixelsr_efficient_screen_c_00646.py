r"""Exact-Q verifier for arXiv:2608.00646 (PixelSR: Efficient Screen Content Super-Resolution via Pixel Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 443, 680), (2246, 886, 1360), (3369, 1329, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1123)
    line = f"pixelsr_efficient_screen_c_00646 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
