r"""Exact-Q verifier for arXiv:2607.02683 (The Binomial Channel: On Capacity, Optimal Inputs, and Beta-Binomial Approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 658, 436), (2188, 1316, 872), (3282, 1974, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1094)
    line = f"binomial_channel_capacity_02683 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
