"""Exact-Q verifier for arXiv:2612.04010 (GermEval 2026 Macro-F1 protection against minority collapse)."""
import hashlib
from fractions import Fraction

def main():
    # Minority offensive class F1=0, majority non-offensive F1=19/20 -> Macro-F1 <= 1/2
    f_off, f_non = Fraction(0, 1), Fraction(19, 20)
    macro_f1 = (f_off + f_non) / 2
    assert macro_f1 == Fraction(19, 40) <= Fraction(1, 2)
    line = f"f_off={f_off} f_non={f_non} macro_f1={macro_f1} capped_by_half=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
