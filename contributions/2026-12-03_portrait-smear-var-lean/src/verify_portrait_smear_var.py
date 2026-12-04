"""Exact-Q verifier for arXiv:2612.04102 (Portrait restoration box-smearing contrast annihilation)."""
import hashlib
from fractions import Fraction

def main():
    a, b = Fraction(180, 1), Fraction(100, 1)
    m = (a + b) / 2
    assert m + m == a + b
    var_orig = (a - m) ** 2 + (b - m) ** 2
    var_smear = (m - m) ** 2 + (m - m) ** 2
    assert var_orig == Fraction(3200, 1) > var_smear == 0
    line = f"mean={m} var_orig={var_orig} var_smear={var_smear}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
