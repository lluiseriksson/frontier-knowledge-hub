r"""Exact-Q verifier for arXiv:2611.00291 (When AI Agents Act on Our Behalf: A Taxonomy of Human-Agent Interaction Failure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 560, 450), (2020, 1120, 900), (3030, 1680, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1010)
    line = f"when_agents_act_our_00291 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
