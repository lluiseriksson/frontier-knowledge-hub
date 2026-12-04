"""Exact-Q verifier for arXiv:2612.00504 (DTA Youden J & Diagnostic Odds Ratio)."""
import hashlib
from fractions import Fraction

def main():
    tp, fn, tn, fp = 85, 15, 90, 10
    se = Fraction(tp, tp + fn)
    sp = Fraction(tn, tn + fp)
    j = se + sp - 1
    dor = (Fraction(tp, fn)) * (Fraction(tn, fp))
    assert Fraction(-1, 1) <= j <= Fraction(1, 1)
    assert j > 0 and dor > 1
    assert (se + sp > 1) == (tp * tn > fp * fn)
    line = f"Se={se} Sp={sp} Youden_J={j} DOR={dor}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
