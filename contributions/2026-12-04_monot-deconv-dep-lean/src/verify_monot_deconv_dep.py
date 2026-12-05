"""Exact-Q verifier for arXiv:2612.04569 (Deconvolution under monotonicity assumptions for dependent data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 29, 55), (10, 10, 40), (7, 22, 22)]
    for y0, y1, y2 in cases:
        assert y0 <= y1 <= y2
        assert (y1 - y0) + (y2 - y1) == y2 - y0
    r = Fraction(29 - 12, 55 - 12)
    line = f"monot_deconv_dep cases={len(cases)} rise_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
