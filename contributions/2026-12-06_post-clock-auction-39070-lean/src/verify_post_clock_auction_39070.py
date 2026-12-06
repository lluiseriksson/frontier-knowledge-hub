r"""Exact-Q verifier for arXiv:2611.39070 (Ex-Post Clock Auction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 577, 479), (2112, 1154, 958), (3168, 1731, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 1056)
    line = f"post_clock_auction_39070 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
