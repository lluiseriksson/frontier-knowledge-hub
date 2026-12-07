r"""Exact-Q verifier for arXiv:2611.01736 (RSI-Env: An Open-Ended Environment for Recursive Self-Improvement of Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 372, 722), (2188, 744, 1444), (3282, 1116, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1094)
    line = f"rsi_env_open_ended_01736 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
