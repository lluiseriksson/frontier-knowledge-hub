"""Exact-Q verifier for arXiv:2612.03605 (Code-switching minority-language Code-Mixing Index positivity)."""
import hashlib
from fractions import Fraction

def main():
    nA, nB = 7, 3
    n = nA + nB
    cmi = Fraction(n - max(nA, nB), n)
    assert cmi == Fraction(3, 10) > 0
    line = f"nA={nA} nB={nB} CMI={cmi}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
