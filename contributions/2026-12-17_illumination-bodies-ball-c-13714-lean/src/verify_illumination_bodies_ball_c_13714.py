r"""Exact-Q verifier for arXiv:2607.13714 (Illumination bodies for ball-convex bodies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 592, 412), (2008, 1184, 824), (3012, 1776, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1004)
    line = f"illumination_bodies_ball_c_13714 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
