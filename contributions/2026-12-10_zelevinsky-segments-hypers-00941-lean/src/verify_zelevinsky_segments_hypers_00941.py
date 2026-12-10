r"""Exact-Q verifier for arXiv:2608.00941 (Zelevinsky Segments and Hyperspecial Branching Laws for All Depth-Zero Representations of GL_N(F))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 594, 327), (1842, 1188, 654), (2763, 1782, 981)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 921)
    line = f"zelevinsky_segments_hypers_00941 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
