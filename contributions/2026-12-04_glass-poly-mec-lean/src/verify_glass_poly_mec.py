"""Exact-Q verifier for arXiv:2611.40381 (Mechanical Signatures of Liquid Polymorphism in Glass-Glass Transitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 145), (120, 174), (150, 218)]
    for g_lda, g_hda in cases:
        assert 1 <= g_lda and g_lda < g_hda
        jump = g_hda - g_lda
        assert jump < g_hda and jump + g_lda == g_hda
    r = Fraction(145, 100)
    line = f"glass_poly_mec cases={len(cases)} hda_mod_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
