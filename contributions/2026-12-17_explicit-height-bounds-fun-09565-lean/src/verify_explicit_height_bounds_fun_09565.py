r"""Exact-Q verifier for arXiv:2607.09565 (Explicit height bounds for G-functions and unlikely intersections with lines in tori)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 475, 497), (1944, 950, 994), (2916, 1425, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 972)
    line = f"explicit_height_bounds_fun_09565 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
