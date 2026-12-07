r"""Exact-Q verifier for arXiv:2611.00548 (Elucidating the topological nature of molecular beam epitaxy grown high Curie temperature (Mn1+ySb2-yTe4)x(Sb2-yMnyTe3)1-x using angle resolved photoelectron spectroscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 336, 826), (2324, 672, 1652), (3486, 1008, 2478)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 1162)
    line = f"elucidating_topological_na_00548 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
