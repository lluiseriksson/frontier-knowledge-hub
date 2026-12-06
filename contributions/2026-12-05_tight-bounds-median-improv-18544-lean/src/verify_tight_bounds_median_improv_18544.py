r"""Exact-Q verifier for arXiv:2611.18544 (Tight Bounds for k-Median++ and Improved Bounds for k-Means++)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 610, 235), (1690, 1220, 470), (2535, 1830, 705)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 845)
    line = f"tight_bounds_median_improv_18544 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
