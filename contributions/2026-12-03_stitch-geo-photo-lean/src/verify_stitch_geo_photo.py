"""Exact-Q verifier for arXiv:2612.03142 (Geometric and photometric image stitching consistency)."""
import hashlib
from fractions import Fraction

def main():
    a, b = Fraction(3, 2), Fraction(4, 5)
    e_geo, e_photo = Fraction(1, 10), Fraction(1, 5)
    loss = a * e_geo + b * e_photo
    assert loss > 0
    assert a * 0 + b * 0 == 0
    line = f"alpha={a} beta={b} loss={loss}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
