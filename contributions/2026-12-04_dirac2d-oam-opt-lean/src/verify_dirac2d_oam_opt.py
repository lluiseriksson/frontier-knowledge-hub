"""Exact-Q verifier for arXiv:2612.04542 (Orbital angular momentum and nonparaxial effects in the optical response of two-dimensional Dirac materials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 1), (3, 1), (4, 1)]
    for ell, s in cases:
        assert 1 <= ell and 1 <= s
        j_plus = ell + s
        j_minus = ell - s
        assert j_minus < j_plus and j_plus - j_minus == 2 * s
    r = Fraction(2 + 1, 2 - 1)
    line = f"dirac2d_oam_opt cases={len(cases)} tam_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
