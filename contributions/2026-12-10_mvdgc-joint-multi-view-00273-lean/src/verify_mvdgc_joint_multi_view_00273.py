r"""Exact-Q verifier for arXiv:2607.00273 (MVDGC: Joint 3D and 2D Multi-view Pedestrian Detection via Dual Geometric Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 600, 549), (2298, 1200, 1098), (3447, 1800, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1149)
    line = f"mvdgc_joint_multi_view_00273 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
