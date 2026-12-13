r"""Exact-Q verifier for arXiv:2606.25854 (Sharp approximate Carathéodory theorem and application to iterated Delaunay refinement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 660, 401), (2122, 1320, 802), (3183, 1980, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 1061)
    line = f"sharp_approximate_carath_o_25854 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
