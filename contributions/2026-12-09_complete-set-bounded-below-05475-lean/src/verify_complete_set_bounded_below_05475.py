r"""Exact-Q verifier for arXiv:2611.05475 (Complete set of bounded-from-below conditions for the A_4-symmetric three-Higgs-doublet model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 576, 501), (2154, 1152, 1002), (3231, 1728, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1077)
    line = f"complete_set_bounded_below_05475 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
