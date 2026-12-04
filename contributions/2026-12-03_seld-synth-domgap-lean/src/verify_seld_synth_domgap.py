"""Exact-Q verifier for arXiv:2612.00250 (SELD synthetic-to-real domain gap & chord distance)."""
import hashlib
from fractions import Fraction

def main():
    u = (Fraction(3, 5), Fraction(4, 5), Fraction(0, 1))
    v = (Fraction(0, 1), Fraction(3, 5), Fraction(4, 5))
    nu2 = sum(a * a for a in u)
    nv2 = sum(b * b for b in v)
    dot = sum(a * b for a, b in zip(u, v))
    chord2 = sum((a - b) ** 2 for a, b in zip(u, v))
    assert nu2 == nv2 == 1
    assert chord2 == nu2 + nv2 - 2 * dot == Fraction(26, 25)
    line = f"dot={dot} chord2={chord2} cosine_law_exact=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
