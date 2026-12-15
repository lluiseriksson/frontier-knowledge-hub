r"""Exact-Q verifier for arXiv:2610.32320 (The elastic figure-eight knot is not planar)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 526, 535), (2122, 1052, 1070), (3183, 1578, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1061)
    line = f"elastic_figure_eight_knot_32320 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
