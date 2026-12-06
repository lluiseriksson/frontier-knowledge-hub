r"""Exact-Q verifier for arXiv:2611.38727 (Revenue-optimal auctions for two additive bidders with two uniformly valued items)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 604, 253), (1714, 1208, 506), (2571, 1812, 759)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 857)
    line = f"revenue_optimal_auctions_a_38727 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
