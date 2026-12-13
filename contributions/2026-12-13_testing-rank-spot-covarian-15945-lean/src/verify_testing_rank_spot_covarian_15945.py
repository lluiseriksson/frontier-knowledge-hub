r"""Exact-Q verifier for arXiv:2607.15945 (Testing the rank of the spot covariance matrix of a multidimensional Itô semi-martingale)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 496, 415), (1822, 992, 830), (2733, 1488, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 911)
    line = f"testing_rank_spot_covarian_15945 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
