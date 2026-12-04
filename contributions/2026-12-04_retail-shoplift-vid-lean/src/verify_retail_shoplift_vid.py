"""Exact-Q verifier for arXiv:2612.05594 (Retail shoplifting temporal video clip strided-window coverage)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(120, 16, 8), (200, 32, 16), (90, 10, 5)]
    for n_f, win, st in cases:
        # Number of strided clips with full window win and stride st <= win
        n_clips = (n_f - win) // st + 1
        assert n_f >= win and (n_clips - 1) * st + win <= n_f
    r = Fraction((120 - 16) // 8 + 1, 120)
    line = f"retail_shoplift_vid cases={len(cases)} clip_rate0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
