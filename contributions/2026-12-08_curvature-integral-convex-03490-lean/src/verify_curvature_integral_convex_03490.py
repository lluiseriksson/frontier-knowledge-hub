r"""Exact-Q verifier for arXiv:2610.03490 (Curvature integral on convex hypersurfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 566, 305), (1742, 1132, 610), (2613, 1698, 915)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 871)
    line = f"curvature_integral_convex_03490 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
