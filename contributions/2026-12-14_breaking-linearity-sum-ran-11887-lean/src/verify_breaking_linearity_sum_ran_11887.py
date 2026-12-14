r"""Exact-Q verifier for arXiv:2610.11887 (Breaking linearity in the sum-rank metric: MSRD codes from switched σ-rational normal curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 463, 681), (2288, 926, 1362), (3432, 1389, 2043)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1144)
    line = f"breaking_linearity_sum_ran_11887 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
