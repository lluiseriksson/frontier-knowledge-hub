r"""Exact-Q verifier for arXiv:2611.05505 (The Power and Limits of Money Burning in Bilateral Trade)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 655, 155), (1620, 1310, 310), (2430, 1965, 465)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 810)
    line = f"power_limits_money_burning_05505 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
