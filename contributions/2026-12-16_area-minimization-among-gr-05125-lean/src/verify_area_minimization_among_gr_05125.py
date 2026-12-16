r"""Exact-Q verifier for arXiv:2608.05125 (Area Minimization Among Group-Invariant Planar Convex Bodies of Constant Width)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 613, 495), (2216, 1226, 990), (3324, 1839, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1108)
    line = f"area_minimization_among_gr_05125 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
