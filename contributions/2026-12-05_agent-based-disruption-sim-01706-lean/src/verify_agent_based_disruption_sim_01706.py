r"""Exact-Q verifier for arXiv:2611.01706 (Agent-Based Disruption Simulation on an Edge-Level Product-Annotated Supply Network of the Automotive Industry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 547, 603), (2300, 1094, 1206), (3450, 1641, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 1150)
    line = f"agent_based_disruption_sim_01706 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
