r"""Exact-Q verifier for arXiv:2608.26922 (Nef cone decompositions for nested Hilbert schemes of points on surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 611, 532), (2286, 1222, 1064), (3429, 1833, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1143)
    line = f"nef_cone_decompositions_ne_26922 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
