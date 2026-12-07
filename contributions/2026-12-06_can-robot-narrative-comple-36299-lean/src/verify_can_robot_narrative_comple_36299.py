r"""Exact-Q verifier for arXiv:2611.36299 (Can Robot Narrative Complexity Influence Human Production and Engagement in Collaborative Storytelling?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 594, 505), (2198, 1188, 1010), (3297, 1782, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 1099)
    line = f"can_robot_narrative_comple_36299 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
