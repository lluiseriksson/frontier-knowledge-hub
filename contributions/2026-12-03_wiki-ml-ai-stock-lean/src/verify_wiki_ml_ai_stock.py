"""Exact-Q verifier for arXiv:2612.03978 (Multilingual AI-assisted Wikipedia knowledge stock expansion)."""
import hashlib
from fractions import Fraction

def main():
    n_en, n_hum, n_ai = 1000, 320, 180
    assert Fraction(n_hum, n_en) < Fraction(n_hum + n_ai, n_en) == Fraction(1, 2)
    line = f"cov_human={Fraction(n_hum,n_en)} cov_total={Fraction(n_hum+n_ai,n_en)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
