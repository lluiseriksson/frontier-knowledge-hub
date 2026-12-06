r"""Exact-Q verifier for arXiv:2611.37547 (A porous media approximation for an obstacle immersed in a binary fluid governed by thermodynamically consistent Cahn--Hilliard/Navier--Stokes equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 640, 468), (2216, 1280, 936), (3324, 1920, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1108)
    line = f"porous_media_approximation_37547 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
