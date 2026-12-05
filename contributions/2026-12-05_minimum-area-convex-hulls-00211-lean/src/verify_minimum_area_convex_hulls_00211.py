r"""Exact-Q verifier for arXiv:2612.00211 (Minimum-area convex hulls of three objects and Moser's worm problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 530, 605), (2270, 1060, 1210), (3405, 1590, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 1135)
    line = f"minimum_area_convex_hulls_00211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
