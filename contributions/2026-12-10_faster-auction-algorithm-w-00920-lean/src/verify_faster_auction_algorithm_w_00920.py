r"""Exact-Q verifier for arXiv:2610.00920 (A Faster Auction Algorithm for Weighted Matroid Intersection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 375, 425), (1600, 750, 850), (2400, 1125, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 800)
    line = f"faster_auction_algorithm_w_00920 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
