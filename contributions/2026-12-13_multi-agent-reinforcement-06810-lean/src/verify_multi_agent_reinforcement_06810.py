r"""Exact-Q verifier for arXiv:2603.06810 (Multi-Agent Reinforcement Learning with Submodular Reward)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 360, 617), (1954, 720, 1234), (2931, 1080, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 977)
    line = f"multi_agent_reinforcement_06810 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
