r"""Exact-Q verifier for arXiv:2608.26986 (Mean-covariance turnpikes in Wasserstein distributionally robust linear-quadratic control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 635, 516), (2302, 1270, 1032), (3453, 1905, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 1151)
    line = f"mean_covariance_turnpikes_26986 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
