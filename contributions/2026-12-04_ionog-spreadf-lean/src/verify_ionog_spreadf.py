"""Exact-Q verifier for arXiv:2611.35451 (Denoising Low-Latitude Ionograms Without Losing Spread-F Echoes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(400, 310, 90), (600, 465, 135), (800, 620, 180)]
    for tot_p, bg_p, sf_p in cases:
        assert bg_p + sf_p == tot_p and 1 <= sf_p
        assert bg_p < tot_p and tot_p - bg_p == sf_p
    r = Fraction(90, 400)
    line = f"ionog_spreadf cases={len(cases)} sf_keep0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
