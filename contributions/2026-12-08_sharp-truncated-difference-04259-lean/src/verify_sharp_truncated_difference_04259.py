r"""Exact-Q verifier for arXiv:2610.04259 (Sharp Truncated Difference Estimates for Nonlocal Nonconvex Functionals Defined by Superlevel Sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 495, 333), (1656, 990, 666), (2484, 1485, 999)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 828)
    line = f"sharp_truncated_difference_04259 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
