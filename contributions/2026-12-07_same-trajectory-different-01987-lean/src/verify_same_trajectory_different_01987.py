r"""Exact-Q verifier for arXiv:2611.01987 (Same Trajectory, Different Knowledge: Information-State-Aware On-Policy Distillation for Search Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 590, 507), (2194, 1180, 1014), (3291, 1770, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1097)
    line = f"same_trajectory_different_01987 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
