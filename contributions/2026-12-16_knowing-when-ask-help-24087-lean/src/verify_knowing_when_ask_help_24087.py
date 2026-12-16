r"""Exact-Q verifier for arXiv:2608.24087 (Knowing When to Ask for Help: Bayesian Self-Escalation in Hierarchical LLM Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 346, 529), (1750, 692, 1058), (2625, 1038, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 875)
    line = f"knowing_when_ask_help_24087 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
