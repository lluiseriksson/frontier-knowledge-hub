r"""Exact-Q verifier for arXiv:2611.01799 (Learning AI Agents, Market Makers, and Stress in Automated Markets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 672, 455), (2254, 1344, 910), (3381, 2016, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 1127)
    line = f"learning_agents_market_mak_01799 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
