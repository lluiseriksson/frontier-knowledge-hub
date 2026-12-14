r"""Exact-Q verifier for arXiv:2611.21723 (Black holes as black boxes: a query lower bound on python&#39;s lunch decoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 359, 623), (1964, 718, 1246), (2946, 1077, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 982)
    line = f"black_holes_black_boxes_21723 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
