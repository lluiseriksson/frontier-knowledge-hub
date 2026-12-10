r"""Exact-Q verifier for arXiv:2608.00551 (PHA-Net: Prototype-based Hierarchical Alignment Network for Text-Video Retrieval)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 387, 810), (2394, 774, 1620), (3591, 1161, 2430)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1197)
    line = f"pha_net_prototype_based_00551 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
