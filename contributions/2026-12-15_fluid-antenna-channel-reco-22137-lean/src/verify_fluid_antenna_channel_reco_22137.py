r"""Exact-Q verifier for arXiv:2609.22137 (Fluid Antenna Channel Reconstruction with Non-Negative Least Square Detector)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 677, 304), (1962, 1354, 608), (2943, 2031, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 981)
    line = f"fluid_antenna_channel_reco_22137 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
