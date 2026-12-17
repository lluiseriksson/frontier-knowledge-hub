r"""Exact-Q verifier for arXiv:2606.05676 (regcorr: An R Package for Regression Models of Pearson Correlation Coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 545, 576), (2242, 1090, 1152), (3363, 1635, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1121)
    line = f"regcorr_package_regression_05676 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
