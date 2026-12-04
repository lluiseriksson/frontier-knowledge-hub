"""Exact-Q verifier for arXiv:2612.00854 (Givens rotation on Stiefel manifold exact norm preservation (3/5, 4/5))."""
import hashlib
from fractions import Fraction

def main():
    c, s = Fraction(3, 5), Fraction(4, 5)
    x, y = Fraction(7, 1), Fraction(11, 1)
    xr = c * x - s * y
    yr = s * x + c * y
    assert c * c + s * s == Fraction(1, 1)
    assert xr * xr + yr * yr == x * x + y * y == Fraction(170, 1)
    line = f"norm2_before={x * x + y * y} norm2_after={xr * xr + yr * yr}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
