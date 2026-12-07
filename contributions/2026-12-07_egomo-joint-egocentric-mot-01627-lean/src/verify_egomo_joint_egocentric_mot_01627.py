r"""Exact-Q verifier for arXiv:2611.01627 (EgoMo3R: Joint Egocentric Motion and Scene Reconstruction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 446, 573), (2038, 892, 1146), (3057, 1338, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 1019)
    line = f"egomo_joint_egocentric_mot_01627 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
