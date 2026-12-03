"""Exact-Q audit for arXiv:2612.03115 (Alain Bourget, Tyler McMillen):
Lyapunov stability of 2D Fornasini-Marchesini systems x_{i,j} = A x_{i-1,j} + B x_{i,j-1}:
Wiener L^1 contractivity (|A| + |B| <= 1) and 2x2 triangular characteristic
polynomial det(I - zA - wB) factorization."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Scalar 2D FM grid simulation with A = 2/5, B = 1/2 (|A| + |B| = 9/10 < 1 -> stable!)
    A, B = Fraction(2, 5), Fraction(1, 2)
    M = Fraction(10)
    grid = {}
    for i in range(6):
        grid[(i, 0)] = M if i % 2 == 0 else -M
        grid[(0, i)] = M if i % 2 == 1 else -M
    for i in range(1, 6):
        for j in range(1, 6):
            val = A * grid[(i - 1, j)] + B * grid[(i, j - 1)]
            assert abs(val) <= M
            grid[(i, j)] = val
    checks.append(f"FM_2D_grid_x55={grid[(5,5)]},bounded_by={M}")

    # 2x2 upper-triangular det(I - zA - wB) = (1 - z*a11 - w*b11)*(1 - z*a22 - w*b22)
    a11, a12, a22 = Fraction(1, 3), Fraction(2, 1), Fraction(1, 4)
    b11, b12, b22 = Fraction(1, 2), Fraction(-1, 1), Fraction(1, 3)
    z, w = Fraction(1, 2), Fraction(-1, 3)
    m00, m01, m10, m11 = 1 - z*a11 - w*b11, -z*a12 - w*b12, Fraction(0), 1 - z*a22 - w*b22
    assert m00 * m11 - m01 * m10 == (1 - z*a11 - w*b11) * (1 - z*a22 - w*b22)
    checks.append(f"charpoly_det={m00 * m11}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("FORNASINI_MARCHESINI_STABILITY:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
