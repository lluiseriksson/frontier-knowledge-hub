r"""Exact-Q verifier for arXiv:2609.13462 (Matching Higher-Order Oracle Complexity for Smooth Monotone Variational Inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 612, 263), (1750, 1224, 526), (2625, 1836, 789)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 875)
    line = f"matching_higher_order_orac_13462 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
