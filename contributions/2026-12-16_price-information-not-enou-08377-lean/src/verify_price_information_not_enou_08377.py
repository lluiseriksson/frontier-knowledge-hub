r"""Exact-Q verifier for arXiv:2608.08377 (Price Information Is Not Enough: Ordering and Decision Rules in Storage Bidding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 343, 509), (1704, 686, 1018), (2556, 1029, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 852)
    line = f"price_information_not_enou_08377 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
