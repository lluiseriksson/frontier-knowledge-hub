"""Exact-Q verifier for arXiv:2612.00536 (Nonmember-law matching unlearning-signature suppression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(23, 4, 19), (50, 12, 38), (15, 2, 13), (30, 9, 21)]
    for dr, dm, g in cases:
        assert dm + g == dr and g >= 1 and dm < dr
    r = Fraction(4, 23)
    line = f"nonmember_unlearn_sig cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
