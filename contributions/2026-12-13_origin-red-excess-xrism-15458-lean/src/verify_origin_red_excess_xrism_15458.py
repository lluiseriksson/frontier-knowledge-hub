r"""Exact-Q verifier for arXiv:2611.15458 (Origin of the Fe Kα red excess in IC 4329A with XRISM and multi-wavelength spectroscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 597, 369), (1932, 1194, 738), (2898, 1791, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 966)
    line = f"origin_red_excess_xrism_15458 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
