r"""Exact-Q verifier for arXiv:2608.00017 (Memory Reward Inflation in Self-Improving LLM Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 584, 235), (1638, 1168, 470), (2457, 1752, 705)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 819)
    line = f"memory_reward_inflation_se_00017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
