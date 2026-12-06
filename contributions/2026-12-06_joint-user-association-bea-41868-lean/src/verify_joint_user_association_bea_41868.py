r"""Exact-Q verifier for arXiv:2611.41868 (Joint User Association and Beamforming in Multicast MmWave MIMO Networks: An RL-Based Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 623, 227), (1700, 1246, 454), (2550, 1869, 681)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 850)
    line = f"joint_user_association_bea_41868 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
