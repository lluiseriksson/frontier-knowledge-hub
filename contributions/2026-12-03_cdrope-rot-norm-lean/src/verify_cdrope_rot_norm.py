"""Exact-Q verifier for arXiv:2612.00675 (CD-RoPE exact 2D rotary norm preservation)."""
import hashlib
from fractions import Fraction

def main():
    # Exact Pythagorean rational rotation (c, s) = (3/5, 4/5) -> c^2 + s^2 = 1
    c, s = Fraction(3, 5), Fraction(4, 5)
    x1, x2 = Fraction(7, 2), Fraction(-5, 3)
    y1 = c * x1 - s * x2
    y2 = s * x1 + c * x2
    assert y1 * y1 + y2 * y2 == (c * c + s * s) * (x1 * x1 + x2 * x2) == x1 * x1 + x2 * x2
    line = f"norm2_in={x1*x1+x2*x2} norm2_rot={y1*y1+y2*y2} exact_isometry=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
