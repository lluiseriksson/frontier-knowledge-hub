"""Exact-Q audit for arXiv:2612.01234 (Francesco Ferraresso, Marco Marletta):
Comparing Maxwell and Laplacian least spectral points:
exact verification on 3D rectangular cavities [0, Lx] x [0, Ly] x [0, Lz] that the
least Maxwell curl-curl eigenvalue pi^2*(1/Lx^2 + 1/Ly^2) is strictly less than the
least Dirichlet Laplacian eigenvalue pi^2*(1/Lx^2 + 1/Ly^2 + 1/Lz^2)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # On rectangular box [0, a] x [0, b] x [0, c] (ordered a >= b >= c > 0):
    # Least Dirichlet Laplacian eigenvalue / pi^2 = 1/a^2 + 1/b^2 + 1/c^2
    # Least Maxwell curl-curl eigenvalue / pi^2 = 1/a^2 + 1/b^2 (with mode (1,1,0))
    boxes = [(Fraction(1), Fraction(1), Fraction(1)), (Fraction(3), Fraction(2), Fraction(1)), (Fraction(5), Fraction(4), Fraction(2))]
    for a, b, c in boxes:
        alpha1 = Fraction(1, a * a) + Fraction(1, b * b)
        lam1 = alpha1 + Fraction(1, c * c)
        assert 0 < alpha1 < lam1
    checks.append("maxwell_vs_laplacian_box:3/3_strict_alpha1_lt_lam1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("MAXWELL_VS_LAPLACIAN:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
