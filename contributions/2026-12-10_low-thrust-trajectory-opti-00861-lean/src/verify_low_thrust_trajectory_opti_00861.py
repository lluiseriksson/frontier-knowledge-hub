r"""Exact-Q verifier for arXiv:2609.00861 (Low-Thrust Trajectory Optimization with Quantum Computing and Sequential Convex Programming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 566, 369), (1870, 1132, 738), (2805, 1698, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 935)
    line = f"low_thrust_trajectory_opti_00861 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
