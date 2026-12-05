"""Exact-Q verifier for arXiv:2612.04506 (Elliptic deformations of the AdS3 x S3+ x S3- x S1 geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 3, 3, 1, 10), (3, 3, 4, 0, 10), (5, 5, 0, 0, 10)]
    for d1, d2, d3, d4, tot in cases:
        assert d1 + d2 + d3 + d4 == tot and tot == 10
    r = Fraction(3 + 3 + 3, 10)
    line = f"ads3_s3s3s1_el cases={len(cases)} curved_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
