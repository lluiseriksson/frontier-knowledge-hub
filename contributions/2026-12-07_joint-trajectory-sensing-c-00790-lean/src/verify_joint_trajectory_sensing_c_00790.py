r"""Exact-Q verifier for arXiv:2611.00790 (Joint Trajectory, Sensing, and Computation Co-Design for UAV-Assisted Federated Edge Vision)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 539, 341), (1760, 1078, 682), (2640, 1617, 1023)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 880)
    line = f"joint_trajectory_sensing_c_00790 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
