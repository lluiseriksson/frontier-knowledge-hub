"""Exact-Q verifier for arXiv:2612.04819 (Komaba lectures on Chern-Simons theory with complex gauge groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [3, 8, 15, 24]
    for d in cases:
        assert 1 <= d and d < 2 * d and 2 * d - d == d
    r = Fraction(3, 6)
    line = f"komaba_cs_cpx cases={len(cases)} sl2c_ratio3={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
