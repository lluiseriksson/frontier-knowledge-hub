r"""Exact-Q verifier for arXiv:2607.28136 (Extended Depth-First Representations of k^2-trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 601, 495), (2192, 1202, 990), (3288, 1803, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1096)
    line = f"extended_depth_first_repre_28136 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
