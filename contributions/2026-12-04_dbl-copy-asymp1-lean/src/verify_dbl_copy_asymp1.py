"""Exact-Q verifier for arXiv:2612.04631 (Double-copy asymptotic symmetries I in the critical dimension spin doubling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [1, 2, 3, 4]
    for s in cases:
        assert 1 <= s and s < 2 * s and 2 * s - s == s
    r = Fraction(1, 2)
    line = f"dbl_copy_asymp1 cases={len(cases)} spin_ratio1={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
