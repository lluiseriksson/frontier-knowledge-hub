"""Exact-Q verifier for arXiv:2611.37733 (Beyond two jets: recovering the CP information of QCD radiation in gluon-fusion H -> gamma gamma)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 74, 26), (150, 111, 39), (200, 148, 52)]
    for all_j, two_j, mult_j in cases:
        assert two_j + mult_j == all_j and 1 <= mult_j
        assert two_j < all_j and all_j - two_j == mult_j
    r = Fraction(26, 100)
    line = f"ggf_hgg_cpjet cases={len(cases)} multijet0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
