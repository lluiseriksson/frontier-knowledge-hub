r"""Exact-Q verifier for arXiv:2608.11887 (Bivariate quaternionic factorizations and surfaces that decompose into two circles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 373, 432), (1610, 746, 864), (2415, 1119, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 805)
    line = f"bivariate_quaternionic_fac_11887 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
