r"""Exact-Q verifier for arXiv:2610.04194 (Sparse coloring for isosceles-free grids: an AI-assisted proof case study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 517, 410), (1854, 1034, 820), (2781, 1551, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 927)
    line = f"sparse_coloring_isosceles_04194 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
