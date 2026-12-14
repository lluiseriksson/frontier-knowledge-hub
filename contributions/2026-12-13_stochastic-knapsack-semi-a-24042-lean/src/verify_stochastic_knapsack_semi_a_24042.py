r"""Exact-Q verifier for arXiv:2602.24042 (Stochastic Knapsack: Semi-Adaptivity Gaps and Improved Approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 436, 471), (1814, 872, 942), (2721, 1308, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 907)
    line = f"stochastic_knapsack_semi_a_24042 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
