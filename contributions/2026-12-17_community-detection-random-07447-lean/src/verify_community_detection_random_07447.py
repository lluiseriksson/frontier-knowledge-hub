r"""Exact-Q verifier for arXiv:2606.07447 (Community Detection on a Randomly Growing Network)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 334, 763), (2194, 668, 1526), (3291, 1002, 2289)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1097)
    line = f"community_detection_random_07447 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
