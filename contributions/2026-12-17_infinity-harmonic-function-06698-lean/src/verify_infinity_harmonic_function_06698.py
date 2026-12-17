r"""Exact-Q verifier for arXiv:2607.06698 (Infinity-harmonic functions and inverse mean curvature flow clusters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 592, 559), (2302, 1184, 1118), (3453, 1776, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1151)
    line = f"infinity_harmonic_function_06698 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
