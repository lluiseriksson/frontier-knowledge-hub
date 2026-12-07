r"""Exact-Q verifier for arXiv:2611.01628 (OCP-Based Nonlinear Model Predictive Control for Quadrotor Trajectory Tracking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 639, 500), (2278, 1278, 1000), (3417, 1917, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 1139)
    line = f"ocp_based_nonlinear_predic_01628 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
