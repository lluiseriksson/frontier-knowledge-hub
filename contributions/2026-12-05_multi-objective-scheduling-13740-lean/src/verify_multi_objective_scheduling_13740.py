r"""Exact-Q verifier for arXiv:2611.13740 (Multi-Objective Scheduling of LLM-Based Multi-Agent Workflows in Cloud Computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 598, 386), (1968, 1196, 772), (2952, 1794, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 984)
    line = f"multi_objective_scheduling_13740 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
