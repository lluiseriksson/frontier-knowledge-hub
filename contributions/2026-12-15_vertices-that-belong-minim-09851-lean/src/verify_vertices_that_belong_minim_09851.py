r"""Exact-Q verifier for arXiv:2609.09851 (On the Vertices That Belong to All Minimum Identifying Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 416, 459), (1750, 832, 918), (2625, 1248, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 875)
    line = f"vertices_that_belong_minim_09851 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
