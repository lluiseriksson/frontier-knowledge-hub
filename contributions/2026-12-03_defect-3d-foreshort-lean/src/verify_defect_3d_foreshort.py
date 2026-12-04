"""Exact-Q verifier for arXiv:2612.01388 (3D surface defect vs 2D oblique foreshortening bias)."""
import hashlib
from fractions import Fraction

def main():
    a3d = Fraction(250, 1)  # cm^2
    cos_tilt = Fraction(3, 5)
    a2d = cos_tilt * a3d
    underest = a3d - a2d
    assert a2d < a3d and underest == (1 - cos_tilt) * a3d == Fraction(100, 1)
    line = f"A3d={a3d} A2d={a2d} underest={underest}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
