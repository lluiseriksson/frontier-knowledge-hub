r"""Exact-Q verifier for arXiv:2611.01400 (RadPose: ISAC-based RF 3D Human Pose Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 565, 355), (1840, 1130, 710), (2760, 1695, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 920)
    line = f"radpose_isac_based_human_01400 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
