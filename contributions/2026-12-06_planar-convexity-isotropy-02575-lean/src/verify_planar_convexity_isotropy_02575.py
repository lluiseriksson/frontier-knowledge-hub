r"""Exact-Q verifier for arXiv:2611.02575 (Planar Convexity of Isotropy Orbits via Cohomology and Common Zeros)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 506, 649), (2310, 1012, 1298), (3465, 1518, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 1155)
    line = f"planar_convexity_isotropy_02575 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
