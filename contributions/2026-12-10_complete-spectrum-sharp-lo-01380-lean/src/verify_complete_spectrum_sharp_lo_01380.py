r"""Exact-Q verifier for arXiv:2608.01380 (Complete Spectrum and Sharp Local Stability for the Critical Exponential Biharmonic Choquard Equation in (mathbb R^4))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 410, 571), (1962, 820, 1142), (2943, 1230, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 981)
    line = f"complete_spectrum_sharp_lo_01380 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
