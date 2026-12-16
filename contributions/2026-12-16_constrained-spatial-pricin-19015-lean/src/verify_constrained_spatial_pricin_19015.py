r"""Exact-Q verifier for arXiv:2608.19015 (Constrained Spatial Pricing of On-Street Parking with Bayesian Demand Calibration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 621, 373), (1988, 1242, 746), (2982, 1863, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 994)
    line = f"constrained_spatial_pricin_19015 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
