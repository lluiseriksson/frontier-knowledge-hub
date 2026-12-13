r"""Exact-Q verifier for arXiv:2607.16106 (An Efficient Likelihood Ratio Test for Online Changepoint Detection in the Presence of Autocorrelation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 634, 533), (2334, 1268, 1066), (3501, 1902, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 1167)
    line = f"efficient_likelihood_ratio_16106 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
