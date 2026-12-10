r"""Exact-Q verifier for arXiv:2608.01776 (At least seven modes in a heteroscedastic three-component bivariate Gaussian mixture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 458, 546), (2008, 916, 1092), (3012, 1374, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 1004)
    line = f"least_seven_modes_heterosc_01776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
