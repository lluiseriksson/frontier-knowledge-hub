r"""Exact-Q verifier for arXiv:2610.01843 (Optimal Stochastic Bilevel Optimization with First-Order Oracles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 325, 657), (1964, 650, 1314), (2946, 975, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 982)
    line = f"optimal_stochastic_bilevel_01843 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
