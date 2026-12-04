"""Exact-Q verifier for arXiv:2612.04178 (Groundwater Darcy flux hydraulic-conductivity monotonicity)."""
import hashlib
from fractions import Fraction

def main():
    h1, h2, l = Fraction(42, 1), Fraction(30, 1), Fraction(100, 1)
    k1, k2 = Fraction(3, 10), Fraction(7, 10)
    q1 = k1 * (h1 - h2) / l
    q2 = k2 * (h1 - h2) / l
    assert Fraction(0, 1) < q1 < q2
    line = f"grad={(h1-h2)/l} q1={q1} q2={q2}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
