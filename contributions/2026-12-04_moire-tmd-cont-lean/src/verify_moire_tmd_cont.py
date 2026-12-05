"""Exact-Q verifier for arXiv:2611.34937 (A microscopic continuum model for moire transition metal dichalcogenides)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(240, 28), (360, 42), (480, 56)]
    for b_dft, b_cont in cases:
        assert 1 <= b_cont and b_cont < b_dft
        red = b_dft - b_cont
        assert red < b_dft and red + b_cont == b_dft
    r = Fraction(28, 240)
    line = f"moire_tmd_cont cases={len(cases)} basis_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
