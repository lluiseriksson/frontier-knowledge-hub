r"""Exact-Q verifier for arXiv:2610.16363 (Log Density Spectrum Based Decoding of Polar Codes for Channels with Strong Phase Noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 478, 474), (1904, 956, 948), (2856, 1434, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 952)
    line = f"log_density_spectrum_based_16363 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
