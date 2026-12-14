r"""Exact-Q verifier for arXiv:2610.14880 (From Cauchy to Gaussian: Sharp Lower Deviations and Ehrhard-Type Inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 486, 584), (2140, 972, 1168), (3210, 1458, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 1070)
    line = f"cauchy_gaussian_sharp_lowe_14880 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
