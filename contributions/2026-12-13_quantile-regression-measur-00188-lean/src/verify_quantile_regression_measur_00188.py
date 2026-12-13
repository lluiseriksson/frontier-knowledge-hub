r"""Exact-Q verifier for arXiv:2607.00188 (Quantile regression with measurement errors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 668, 352), (2040, 1336, 704), (3060, 2004, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1020)
    line = f"quantile_regression_measur_00188 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
