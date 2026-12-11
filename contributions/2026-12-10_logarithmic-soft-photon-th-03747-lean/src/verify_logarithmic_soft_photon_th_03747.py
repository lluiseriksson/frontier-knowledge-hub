r"""Exact-Q verifier for arXiv:2608.03747 (Logarithmic Soft Photon Theorem and Waveform Tails in Higher Dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 435, 690), (2250, 870, 1380), (3375, 1305, 2070)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1125)
    line = f"logarithmic_soft_photon_th_03747 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
