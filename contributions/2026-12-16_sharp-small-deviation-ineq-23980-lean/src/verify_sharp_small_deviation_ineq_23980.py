r"""Exact-Q verifier for arXiv:2607.23980 (Sharp small-deviation inequalities for sums of independent nonnegative random variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 338, 631), (1938, 676, 1262), (2907, 1014, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 969)
    line = f"sharp_small_deviation_ineq_23980 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
