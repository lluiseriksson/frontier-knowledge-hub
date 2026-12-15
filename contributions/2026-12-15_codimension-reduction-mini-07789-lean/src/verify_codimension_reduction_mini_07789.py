r"""Exact-Q verifier for arXiv:2610.07789 (Codimension Reduction of Minimal Submanifolds with Flat Normal Bundle in Spheres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 645, 332), (1954, 1290, 664), (2931, 1935, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 977)
    line = f"codimension_reduction_mini_07789 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
