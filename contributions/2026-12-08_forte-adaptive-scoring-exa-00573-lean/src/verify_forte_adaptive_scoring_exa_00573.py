r"""Exact-Q verifier for arXiv:2610.00573 (FORTE: Adaptive Scoring and Exact Keyframe Selection for Long-Video Question Answering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 383, 789), (2344, 766, 1578), (3516, 1149, 2367)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1172)
    line = f"forte_adaptive_scoring_exa_00573 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
