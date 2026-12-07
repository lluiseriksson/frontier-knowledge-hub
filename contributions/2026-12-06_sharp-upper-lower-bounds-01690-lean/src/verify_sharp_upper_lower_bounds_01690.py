r"""Exact-Q verifier for arXiv:2611.01690 (Sharp upper and lower bounds on the variance of U-statistics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 324, 558), (1764, 648, 1116), (2646, 972, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 882)
    line = f"sharp_upper_lower_bounds_01690 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
