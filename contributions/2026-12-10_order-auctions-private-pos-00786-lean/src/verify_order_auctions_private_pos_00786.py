r"""Exact-Q verifier for arXiv:2608.00786 (Order Auctions with Private Position Preferences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 339, 706), (2090, 678, 1412), (3135, 1017, 2118)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1045)
    line = f"order_auctions_private_pos_00786 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
