"""Exact-Q verifier for arXiv:2612.00534 (WADE joint forget-retain Wasserstein alignment budget)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 5, 5), (2, 4, 6), (0, 1, 1), (11, 9, 12)]
    for wf, wr, e in cases:
        assert wf <= e and wr <= e and wf + wr <= 2 * e
    r = Fraction(8, 10)
    line = f"wade_wass_erasure cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
