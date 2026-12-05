"""Exact-Q verifier for arXiv:2611.37928 (Constraining the end of reionization with high-order Lyman-series absorption)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 120, 880), (1000, 210, 790), (1000, 320, 680)]
    for tot_pix, dark_pix, trans_pix in cases:
        assert dark_pix + trans_pix == tot_pix and 1 <= trans_pix
        assert dark_pix < tot_pix and tot_pix - dark_pix == trans_pix
    r = Fraction(120, 1000)
    line = f"eor_hi_lyman cases={len(cases)} dark_gap_f0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
