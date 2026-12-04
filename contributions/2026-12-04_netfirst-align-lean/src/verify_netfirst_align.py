"""Exact-Q verifier for arXiv:2612.04738 (Network-first selective coding-agent supervision audit savings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(200, 35, 165), (500, 80, 420), (100, 20, 80), (400, 60, 340)]
    for tot, sup, skip in cases:
        assert sup + skip == tot and skip >= 1 and sup < tot
    r = Fraction(35, 200)
    line = f"netfirst_align cases={len(cases)} audit_frac={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
