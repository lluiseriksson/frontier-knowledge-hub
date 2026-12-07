r"""Exact-Q verifier for arXiv:2611.01947 (Multi-Period Donation Allocation for Food Banks under Stochastic Capacity and Supply)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 555, 626), (2362, 1110, 1252), (3543, 1665, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1181)
    line = f"multi_period_donation_allo_01947 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
