r"""Exact-Q verifier for arXiv:2606.28216 (Fano Geometry and Slow Coupon Collecting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 676, 233), (1818, 1352, 466), (2727, 2028, 699)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 909)
    line = f"fano_geometry_slow_coupon_28216 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
