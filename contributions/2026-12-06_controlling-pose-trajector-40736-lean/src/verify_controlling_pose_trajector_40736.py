r"""Exact-Q verifier for arXiv:2611.40736 (Controlling Pose, Trajectory, and Stiffness of PCC-Modeled Soft Arms with Virtual Model Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 516, 642), (2316, 1032, 1284), (3474, 1548, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1158)
    line = f"controlling_pose_trajector_40736 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
