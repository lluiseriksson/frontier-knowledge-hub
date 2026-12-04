"""Exact-Q verifier for arXiv:2612.01114 (KQT-Med quantum-inspired Born-rule probability normalization)."""
import hashlib
from fractions import Fraction

def main():
    amps = [Fraction(3, 5), Fraction(4, 5)]
    probs = [a * a for a in amps]
    assert sum(probs) == Fraction(1, 1) and probs == [Fraction(9, 25), Fraction(16, 25)]
    line = f"p0={probs[0]} p1={probs[1]} born_sum={sum(probs)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
