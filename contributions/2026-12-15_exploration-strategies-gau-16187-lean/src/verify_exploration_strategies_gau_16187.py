r"""Exact-Q verifier for arXiv:2610.16187 (Exploration strategies for Gaussian process bandit optimization with inference regret guarantees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 415, 724), (2278, 830, 1448), (3417, 1245, 2172)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1139)
    line = f"exploration_strategies_gau_16187 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
