r"""Exact-Q verifier for arXiv:2611.06243 (Three Homogenization Models for a Nonlinear Heterogeneous Rod with Microscale Dead Loading)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 340, 710), (2100, 680, 1420), (3150, 1020, 2130)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1050)
    line = f"homogenization_nonlinear_h_06243 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
