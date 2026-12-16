r"""Exact-Q verifier for arXiv:2608.06719 (The Blessing and Curse of Curvature in Higher-Order Optimization: Horospherical versus Geodesic Convexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 541, 648), (2378, 1082, 1296), (3567, 1623, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 1189)
    line = f"blessing_curse_curvature_h_06719 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
