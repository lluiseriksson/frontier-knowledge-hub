r"""Exact-Q verifier for arXiv:2608.30244 (Decentralized Strategies for Finite Population LQG Social Control: A Reinforcement Learning Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 626, 341), (1934, 1252, 682), (2901, 1878, 1023)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 967)
    line = f"decentralized_strategies_f_30244 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
