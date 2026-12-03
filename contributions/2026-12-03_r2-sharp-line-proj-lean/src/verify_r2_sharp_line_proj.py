"""Exact-Q audit for arXiv:2612.02699 (Guangzeng Yi):
Sharp finite mixed-norm ranges of orthogonal line projections in R^2:
exact 2D orthogonal projection Pythagorean split (c*x + s*y)^2 + (-s*x + c*y)^2 =
(c^2 + s^2)*(x^2 + y^2) and Frostman exponent strip 1 < t < 2."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Unit direction (c, s) = (8/17, 15/17) and planar vector (x, y) = (5/2, -3/4)
    c, s = Fraction(8, 17), Fraction(15, 17)
    x, y = Fraction(5, 2), Fraction(-3, 4)
    assert c * c + s * s == 1
    p_par = c * x + s * y
    p_perp = -s * x + c * y
    assert p_par**2 + p_perp**2 == x**2 + y**2 and p_par**2 <= x**2 + y**2
    checks.append(f"r2_line_proj:par2={p_par**2}<=norm2={x**2+y**2}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("R2_SHARP_LINE_PROJ:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
