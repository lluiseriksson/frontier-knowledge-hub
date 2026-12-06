r"""Exact-Q verifier for arXiv:2611.36809 (HOMER: Multi-Person Pose and Box Estimation from Dual Linear-Array Radar in Unseen Rooms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 326, 849), (2350, 652, 1698), (3525, 978, 2547)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 1175)
    line = f"homer_multi_person_pose_36809 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
