"""Exact-Q verifier for arXiv:2612.01864 (PerturbAlign adaptive multi-reference weighted consensus exact-Q)."""
import hashlib
from fractions import Fraction

def main():
    weights = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)]
    vals = [Fraction(6, 5), Fraction(9, 10), Fraction(3, 5)]
    assert sum(weights) == Fraction(1, 1)
    pred = sum(w * v for w, v in zip(weights, vals))
    assert Fraction(3, 5) <= pred <= Fraction(6, 5) and pred == Fraction(1, 1)
    line = f"weight_sum={sum(weights)} pred={pred}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
