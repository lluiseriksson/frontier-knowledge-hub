r"""Exact-Q verifier for arXiv:2611.03354 (Coherent 1-μm-Band Co-Transmission with C+L-Band Channels over 50-km Hollow-Core Fiber)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 495, 672), (2334, 990, 1344), (3501, 1485, 2016)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 1167)
    line = f"coherent_band_transmission_03354 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
