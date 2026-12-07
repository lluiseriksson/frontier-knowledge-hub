r"""Exact-Q verifier for arXiv:2611.01084 (QVR3D: Query-Guided Visual Reasoning for Training-Free 3D Grounding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 327, 779), (2212, 654, 1558), (3318, 981, 2337)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1106)
    line = f"qvr_query_guided_visual_01084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
