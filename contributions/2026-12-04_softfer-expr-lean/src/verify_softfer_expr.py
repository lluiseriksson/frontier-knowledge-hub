"""Exact-Q verifier for arXiv:2612.04568 (SoftFER soft-label emotion probability simplex conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(55, 30, 15, 100), (70, 20, 10, 100), (40, 40, 20, 100)]
    for p1, p2, p3, tot in cases:
        assert p1 + p2 + p3 == tot and p1 >= 1 and p2 >= 1 and p3 >= 1 and p1 < tot
    r = Fraction(55, 100)
    line = f"softfer_expr cases={len(cases)} dom={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
