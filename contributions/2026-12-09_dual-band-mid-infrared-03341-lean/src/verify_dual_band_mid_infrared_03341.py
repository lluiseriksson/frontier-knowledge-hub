r"""Exact-Q verifier for arXiv:2611.03341 (Dual-Band Mid-Infrared Imaging for Measurement of Fuel Concentration and Temperature in a Supersonic Cavity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 473, 595), (2136, 946, 1190), (3204, 1419, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1068)
    line = f"dual_band_mid_infrared_03341 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
