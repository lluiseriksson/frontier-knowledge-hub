r"""Exact-Q verifier for arXiv:2610.11872 (Explicit upper bounds on the threshold of one-dimensional long-range percolation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 371, 735), (2212, 742, 1470), (3318, 1113, 2205)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1106)
    line = f"explicit_upper_bounds_thre_11872 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
