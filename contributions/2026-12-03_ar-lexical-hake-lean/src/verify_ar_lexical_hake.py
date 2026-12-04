"""Exact-Q verifier for arXiv:2612.01283 (AR French lexical learning Hake normalized gain)."""
import hashlib
from fractions import Fraction

def main():
    p0, p1, m_max = 12, 18, 20
    hake = Fraction(p1 - p0, m_max - p0)
    assert Fraction(0, 1) < hake <= Fraction(1, 1)
    assert hake == Fraction(3, 4)
    line = f"pre={p0} post={p1} max={m_max} hake_gain={hake}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
