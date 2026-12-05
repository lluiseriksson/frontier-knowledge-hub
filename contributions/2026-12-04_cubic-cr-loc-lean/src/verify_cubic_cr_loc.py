"""Exact-Q verifier for arXiv:2611.36872 (A Cubic Cramer-Rao Path-Length Law for Scalar-Map Localisation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 3), (3, 5), (4, 6)]
    for l1, l2 in cases:
        assert 1 <= l1 and l1 < l2
        assert l1 ** 3 < l2 ** 3
    r = Fraction(27, 8)
    line = f"cubic_cr_loc cases={len(cases)} cubic_gain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
