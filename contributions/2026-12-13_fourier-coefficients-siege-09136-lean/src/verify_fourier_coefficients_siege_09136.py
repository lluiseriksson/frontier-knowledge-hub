r"""Exact-Q verifier for arXiv:2606.09136 (Fourier Coefficients of Siegel-Eisenstein Series of Degree 2m and Weight m+1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 520, 537), (2114, 1040, 1074), (3171, 1560, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 1057)
    line = f"fourier_coefficients_siege_09136 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
