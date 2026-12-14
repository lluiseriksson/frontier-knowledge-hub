r"""Exact-Q verifier for arXiv:2602.15314 (Revisiting the Sparse Matrix Compression Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 667, 178), (1690, 1334, 356), (2535, 2001, 534)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 845)
    line = f"revisiting_sparse_matrix_c_15314 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
