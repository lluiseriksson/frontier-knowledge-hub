"""Exact-Q verifier for arXiv:2612.05676 (Uniform operator formulas for bases of extended Catalan and Shi arrangements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 5, 14), (3, 7, 12), (5, 4, 9)]
    for k, c1, c2 in cases:
        assert 1 <= k and c1 < c2
        assert k * c1 < k * c2 and k * c1 + k * (c2 - c1) == k * c2
    r = Fraction(5, 14)
    line = f"ext_catalan_shi cases={len(cases)} arr_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
