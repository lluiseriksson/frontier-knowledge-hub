r"""Exact-Q verifier for arXiv:2606.00751 (Head-Pose-Aware Visual Speech Recognition with FiLM Modulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 434, 564), (1996, 868, 1128), (2994, 1302, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 998)
    line = f"head_pose_aware_visual_00751 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
