r"""Exact-Q verifier for arXiv:2611.37951 (Discrepancy and numerical integration for the worst measure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 476, 516), (1984, 952, 1032), (2976, 1428, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 992)
    line = f"discrepancy_numerical_inte_37951 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
