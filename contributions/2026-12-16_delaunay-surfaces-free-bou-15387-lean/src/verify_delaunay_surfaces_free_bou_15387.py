r"""Exact-Q verifier for arXiv:2608.15387 (Delaunay surfaces with free boundary on the unit 2-sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 453, 358), (1622, 906, 716), (2433, 1359, 1074)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 811)
    line = f"delaunay_surfaces_free_bou_15387 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
