"""Exact-Q verifier for arXiv:2612.00836 (Code vulnerability detection agent attention dilution)."""
import hashlib
from fractions import Fraction

def main():
    v, b, d = 15, 85, 200
    s_clean = Fraction(v, v + b)
    s_diluted = Fraction(v, v + b + d)
    assert s_diluted < s_clean and s_clean / s_diluted == Fraction(3, 1)
    line = f"clean_share={s_clean} diluted_share={s_diluted} dilution=3x"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
