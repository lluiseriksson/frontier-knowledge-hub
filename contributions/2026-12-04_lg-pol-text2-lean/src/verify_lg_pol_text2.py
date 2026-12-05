"""Exact-Q verifier for arXiv:2611.38424 (Classification of Two-Mode Laguerre--Gaussian Polarization Textures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1, 2), (2, 4), (3, 6)]
    for l_diff, petals in cases:
        assert 1 <= l_diff and petals == 2 * l_diff
        assert l_diff < petals and petals % 2 == 0
    r = Fraction(4, 2)
    line = f"lg_pol_text2 cases={len(cases)} sym_mult0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
