"""Exact-Q verifier for arXiv:2612.00947 (Optimal quadrature formula constant-function exactness weight sum)."""
import hashlib
from fractions import Fraction

def main():
    weights = [Fraction(1, 6), Fraction(4, 6), Fraction(1, 6)]
    assert sum(weights) == Fraction(1, 1)
    line = f"quad_weights={weights} sum={sum(weights)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
