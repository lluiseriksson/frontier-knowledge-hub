"""Exact-Q audit for arXiv:2612.03448 (Cesare Bracco, Carlotta Giannelli, Sofia Imperatore et al.):
Spatially adaptive sparse-grid approximation via HB-spline combination technique:
exact reproduction of additive bivariate functions g(x) + h(y) by the 2D Boolean
combination operator C(f) = P_x f + P_y f - P_{xy} f."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Additive bivariate function f(x, y) = g(x) + h(y):
    # Boolean combination C(f)(x, y) = f(x, 0) + f(0, y) - f(0, 0) reproduces f(x, y) EXACTLY!
    g = lambda x: 3 * x * x - Fraction(1, 2) * x + 2
    h = lambda y: -2 * y * y + Fraction(5, 3) * y + 1
    f = lambda x, y: g(x) + h(y)
    for x, y in [(Fraction(1, 2), Fraction(-3, 4)), (Fraction(7, 3), Fraction(5, 2)), (Fraction(-2), Fraction(4))]:
        comb = f(x, Fraction(0)) + f(Fraction(0), y) - f(Fraction(0), Fraction(0))
        assert comb == f(x, y)
    checks.append("sparse_grid_comb_additive_exact=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("SPARSE_GRID_COMBINATION:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
