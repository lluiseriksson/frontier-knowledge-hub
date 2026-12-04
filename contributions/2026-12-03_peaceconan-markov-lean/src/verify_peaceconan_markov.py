"""Exact-Q verifier for arXiv:2612.03629 (PeaceCONAN discrete stochastic persona Markov conservation)."""
import hashlib
from fractions import Fraction

def main():
    x = [Fraction(1, 2), Fraction(3, 10), Fraction(1, 5)]
    P = [
        [Fraction(1, 2), Fraction(3, 10), Fraction(1, 5)],
        [Fraction(1, 4), Fraction(1, 2), Fraction(1, 4)],
        [Fraction(2, 5), Fraction(2, 5), Fraction(1, 5)],
    ]
    assert sum(x) == 1 and all(sum(r) == 1 for r in P)
    y = [sum(x[i] * P[i][j] for i in range(3)) for j in range(3)]
    assert sum(y) == 1
    line = f"x_sum={sum(x)} y={y} y_sum={sum(y)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
