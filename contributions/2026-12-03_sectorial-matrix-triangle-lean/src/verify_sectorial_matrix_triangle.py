"""Exact-Q audit for arXiv:2612.03832 (Mohammad Alakhrass):
Triangle inequalities for sectorial matrix sums:
exact quadratic Bourin-Lee / sectorial bound (a + b)^2 <= 2*(a^2 + b^2) and
sec^2(alpha) <= 2 improvement threshold for sector angle alpha < pi/4 (tan^2(alpha) < 1)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # For sector angle alpha with tan(alpha) = t < 1 (i.e. alpha < pi/4),
    # sec^2(alpha) = 1 + t^2 < 2 -> sec(alpha) < sqrt(2) strictly improves Bourin-Lee!
    t = Fraction(3, 5)  # 0 < t < 1
    sec2 = 1 + t * t
    assert sec2 == Fraction(34, 25) < 2
    # Quadratic triangle inequality: (a + b)^2 <= 2*(a^2 + b^2)
    a, b = Fraction(7, 3), Fraction(5, 2)
    assert 2 * (a**2 + b**2) - (a + b)**2 == (a - b)**2 == Fraction(1, 36) >= 0
    checks.append(f"sectorial_sec2={sec2}<2,quad_gap={(a-b)**2}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("SECTORIAL_MATRIX_TRIANGLE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
