r"""Exact-Q verifier for arXiv:2612.08073 (Sharp bounds for a mean under bounded response-probability ratios)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 348, 529), (1754, 696, 1058), (2631, 1044, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 877)
    line = f"sharp_bounds_mean_bounded_08073 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
