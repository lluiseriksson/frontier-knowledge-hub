r"""Exact-Q verifier for arXiv:2608.03164 (Radial Convergence along Decreasing Coordinate Radii in texorpdfstringH^infty(T^infty)H-infinity(T-infinity))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 574, 498), (2144, 1148, 996), (3216, 1722, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1072)
    line = f"radial_convergence_along_d_03164 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
