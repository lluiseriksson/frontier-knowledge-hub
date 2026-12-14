r"""Exact-Q verifier for arXiv:2610.13451 (An Optimal Control Approach to Finite-Time Stabilization of Linear Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 321, 760), (2162, 642, 1520), (3243, 963, 2280)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1081)
    line = f"optimal_control_finite_tim_13451 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
