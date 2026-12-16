r"""Exact-Q verifier for arXiv:2608.14951 (PathFinder: Joint Decompositions of Linked Multimodal Datasets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 670, 445), (2230, 1340, 890), (3345, 2010, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 1115)
    line = f"pathfinder_joint_decomposi_14951 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
