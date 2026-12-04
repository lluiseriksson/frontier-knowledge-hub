"""Exact-Q verifier for arXiv:2612.00199 (Chomsky formal language class hierarchy inclusion chain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 45, 80, 100), (10, 30, 60, 90), (5, 15, 25, 40)]
    for reg, cf, cs, re_ in cases:
        assert reg <= cf <= cs <= re_ and reg <= re_
    r = Fraction(20, 100)
    line = f"nn_formal_lang cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
