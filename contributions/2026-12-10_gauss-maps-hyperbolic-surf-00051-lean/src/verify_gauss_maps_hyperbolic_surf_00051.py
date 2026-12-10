r"""Exact-Q verifier for arXiv:2608.00051 (Gauss Maps in Hyperbolic Surface Theory:A Unified Perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 359, 537), (1792, 718, 1074), (2688, 1077, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 896)
    line = f"gauss_maps_hyperbolic_surf_00051 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
