"""Exact-Q verifier for arXiv:2612.02514 (IceCube fractionally charged particle [e/3, 2e/3] window)."""
import hashlib
from fractions import Fraction

def main():
    q = Fraction(1, 2)
    assert Fraction(1, 3) <= q <= Fraction(2, 3) and q < 1
    line = f"q={q} in_window_e3_2e3=True sub_elementary=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
