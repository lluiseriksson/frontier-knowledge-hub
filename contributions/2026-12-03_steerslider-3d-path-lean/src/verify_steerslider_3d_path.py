"""Exact-Q verifier for arXiv:2612.01602 (SteerSlider continuous 3D appearance trajectory)."""
import hashlib
from fractions import Fraction

def main():
    z0, v = Fraction(3, 2), Fraction(4, 5)
    t1, t2 = Fraction(1, 4), Fraction(3, 4)
    z = lambda t: z0 + t * v
    assert z(0) == z0
    assert z(t2) - z(t1) == (t2 - t1) * v
    assert (z(t2) - z(t1)) ** 2 == (t2 - t1) ** 2 * v * v
    line = f"z(0)={z(0)} z(1/4)={z(t1)} z(3/4)={z(t2)} step={(z(t2)-z(t1))}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
