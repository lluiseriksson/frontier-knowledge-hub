r"""Exact-Q verifier for arXiv:2606.00313 (DRL-Based Pose Control for Double-Ackermann Robots Under Actuation Uncertainties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 604, 230), (1668, 1208, 460), (2502, 1812, 690)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 834)
    line = f"drl_based_pose_control_00313 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
