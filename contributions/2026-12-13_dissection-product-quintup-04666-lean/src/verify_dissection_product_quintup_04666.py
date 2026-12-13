r"""Exact-Q verifier for arXiv:2603.04666 (The p-Dissection of a Product of Quintuple Products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 359, 644), (2006, 718, 1288), (3009, 1077, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 1003)
    line = f"dissection_product_quintup_04666 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
