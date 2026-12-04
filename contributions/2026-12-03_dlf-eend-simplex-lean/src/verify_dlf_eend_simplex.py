"""Exact-Q verifier for arXiv:2612.01778 (DLF-EEND dynamic layer fusion simplex bounds)."""
import hashlib
from fractions import Fraction

def main():
    weights = [Fraction(1, 5), Fraction(1, 2), Fraction(3, 10)]
    assert sum(weights) == 1
    layers = [Fraction(-2, 5), Fraction(3, 5), Fraction(9, 10)]
    fused = sum(w * h for w, h in zip(weights, layers))
    assert min(layers) <= fused <= max(layers)
    line = f"weights={weights} fused={fused} range=[{min(layers)},{max(layers)}]"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
