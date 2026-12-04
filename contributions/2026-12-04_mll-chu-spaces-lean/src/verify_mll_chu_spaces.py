"""Exact-Q verifier for arXiv:2612.05047 (Multiplicative Linear Logic Chu-space involution duality (A^perp)^perp = A)."""
import hashlib
from fractions import Fraction

def chu_dual(mat):
    # Transpose of a Chu space matrix (A, X, r) -> (X, A, r^T)
    rows, cols = len(mat), len(mat[0])
    return [[mat[r][c] for r in range(rows)] for c in range(cols)]

def main():
    mats = [[[1, 0, 1], [0, 1, 0]], [[1, 1], [0, 1], [1, 0]]]
    for m in mats:
        assert chu_dual(chu_dual(m)) == m
    r = Fraction(len(mats[0]), len(mats[0][0]))
    line = f"mll_chu_spaces cases={len(mats)} dim_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
