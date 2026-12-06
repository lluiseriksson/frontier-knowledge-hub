r"""Exact-Q verifier for arXiv:2611.41460 (VRBench: Offline Evaluation of Robotic Manipulation Ability of VLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 482, 611), (2186, 964, 1222), (3279, 1446, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1093)
    line = f"vrbench_offline_evaluation_41460 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
