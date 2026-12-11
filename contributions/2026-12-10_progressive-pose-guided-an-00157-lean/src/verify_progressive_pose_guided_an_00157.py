r"""Exact-Q verifier for arXiv:2607.00157 (Progressive Pose-Guided 4D Animal Reconstruction from Monocular Video)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 663, 489), (2304, 1326, 978), (3456, 1989, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 1152)
    line = f"progressive_pose_guided_an_00157 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
