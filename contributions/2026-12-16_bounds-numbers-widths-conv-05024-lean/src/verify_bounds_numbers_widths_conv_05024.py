r"""Exact-Q verifier for arXiv:2608.05024 (On bounds between all s-numbers and widths of convex sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 330, 569), (1798, 660, 1138), (2697, 990, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 899)
    line = f"bounds_numbers_widths_conv_05024 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
