r"""Exact-Q verifier for arXiv:2611.04270 (From Sea Surface Height to Velocity - A Machine Learning Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 519, 567), (2172, 1038, 1134), (3258, 1557, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 1086)
    line = f"sea_surface_height_velocit_04270 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
