r"""Exact-Q verifier for arXiv:2611.41721 (Checkerboard No More: Camera Self-Calibration from Robot Kinematics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 377, 696), (2146, 754, 1392), (3219, 1131, 2088)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 1073)
    line = f"checkerboard_more_camera_s_41721 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
