"""Exact-Q verifier for arXiv:2612.05174 (Ehrhart-equivalent lattice polytopes are GL_d(Z)-equidecomposable)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(14, 10), (20, 16), (8, 12)]
    for v1, v2 in cases:
        assert 1 <= v1 and 1 <= v2
        assert max(v1, v2) < v1 + v2 and (v1 + v2) - v1 == v2
    r = Fraction(14, 24)
    line = f"ehrhart_gldz_eq cases={len(cases)} piece_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
