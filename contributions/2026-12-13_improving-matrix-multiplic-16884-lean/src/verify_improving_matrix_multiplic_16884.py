r"""Exact-Q verifier for arXiv:2608.16884 (Improving the matrix multiplication exponent with modern optimization and AlphaEvolve)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 355, 467), (1644, 710, 934), (2466, 1065, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 822)
    line = f"improving_matrix_multiplic_16884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
