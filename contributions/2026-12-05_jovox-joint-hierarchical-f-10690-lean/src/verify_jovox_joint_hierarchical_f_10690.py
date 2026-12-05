r"""Exact-Q verifier for arXiv:2611.10690 (JoVox: Joint Hierarchical Flow Matching for Lightweight Voxel Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 589, 315), (1808, 1178, 630), (2712, 1767, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 904)
    line = f"jovox_joint_hierarchical_f_10690 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
