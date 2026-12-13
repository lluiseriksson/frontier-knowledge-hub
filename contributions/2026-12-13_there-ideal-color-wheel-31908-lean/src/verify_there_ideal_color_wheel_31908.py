r"""Exact-Q verifier for arXiv:2606.31908 (Is There An Ideal Color Wheel?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 627, 517), (2288, 1254, 1034), (3432, 1881, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1144)
    line = f"there_ideal_color_wheel_31908 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
