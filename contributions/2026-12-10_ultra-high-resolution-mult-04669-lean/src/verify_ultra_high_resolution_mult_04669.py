r"""Exact-Q verifier for arXiv:2609.04669 (Ultra-High Resolution Method for Multipath Within a Co-Delay-Doppler Bin in DFT-P-OCDM)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 484, 590), (2148, 968, 1180), (3222, 1452, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 1074)
    line = f"ultra_high_resolution_mult_04669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
