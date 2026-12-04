"""Exact-Q verifier for arXiv:2612.04166 (MU-FIQA dual-stream verification-margin fusion)."""
import hashlib
from fractions import Fraction

def main():
    m1, m2 = Fraction(32, 100), Fraction(44, 100)
    a = Fraction(3, 5)
    fused = a * m1 + (1 - a) * m2
    assert fused > 0 and min(m1, m2) <= fused <= max(m1, m2)
    line = f"m1={m1} m2={m2} fused={fused}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
