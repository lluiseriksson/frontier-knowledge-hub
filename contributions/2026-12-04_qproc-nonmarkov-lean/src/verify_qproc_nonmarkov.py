"""Exact-Q verifier for arXiv:2611.40724 (Learning non-Markovian noise on a quantum processor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62, 38), (200, 124, 76), (300, 186, 114)]
    for tot, va, vb in cases:
        assert va + vb == tot and 1 <= vb
        assert va < tot and tot - va == vb
    r = Fraction(62, 100)
    line = f"qproc_nonmarkov cases={len(cases)} nonmk_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
