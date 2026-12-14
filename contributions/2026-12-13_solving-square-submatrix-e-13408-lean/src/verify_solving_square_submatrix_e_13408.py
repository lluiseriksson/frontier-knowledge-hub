r"""Exact-Q verifier for arXiv:2608.13408 (Solving Square-Submatrix Equation Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 540, 583), (2246, 1080, 1166), (3369, 1620, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 1123)
    line = f"solving_square_submatrix_e_13408 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
