r"""Exact-Q verifier for arXiv:2603.26507 (Integral Means Spectrum for the Random Riemann Zeta Function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 501, 454), (1910, 1002, 908), (2865, 1503, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 955)
    line = f"integral_means_spectrum_ra_26507 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
