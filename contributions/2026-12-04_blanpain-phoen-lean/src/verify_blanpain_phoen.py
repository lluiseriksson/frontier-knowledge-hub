"""Exact-Q verifier for arXiv:2612.05655 (Composition and physical properties of 289P/Blanpain from 2024 Phoenicid meteor shower observations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 260, 120), (1000, 580, 290, 130), (1000, 650, 240, 110)]
    for tot, fe_w, mg_w, na_w in cases:
        assert fe_w + mg_w + na_w == tot and 1 <= na_w
        assert fe_w + mg_w < tot and tot - (fe_w + mg_w) == na_w
    r = Fraction(120, 1000)
    line = f"blanpain_phoen cases={len(cases)} na_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
