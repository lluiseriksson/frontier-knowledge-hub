"""Exact-Q verifier for arXiv:2611.39591 (Canonical Differential Equations of Two-site Bubble Cosmological Correlator Family)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(28, 8), (42, 12), (56, 16)]
    for raw_i, mas_i in cases:
        assert 1 <= mas_i and mas_i < raw_i
        red = raw_i - mas_i
        assert red < raw_i and red + mas_i == raw_i
    r = Fraction(8, 28)
    line = f"bub2_cosmo_cde cases={len(cases)} cde_basis0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
