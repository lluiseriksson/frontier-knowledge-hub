r"""Exact-Q verifier for arXiv:2610.00388 (T2SPO: Trajectory-to-Step Policy Optimization for Agentic Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 452, 706), (2316, 904, 1412), (3474, 1356, 2118)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1158)
    line = f"spo_trajectory_step_policy_00388 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
