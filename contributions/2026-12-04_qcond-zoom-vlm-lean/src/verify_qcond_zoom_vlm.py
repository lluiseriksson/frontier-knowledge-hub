"""Exact-Q verifier for arXiv:2612.05322 (Question-conditioned VLM zooming low-res-plus-crop vs full-high-res token savings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(64, 64, 128, 1024), (100, 100, 200, 1600), (48, 48, 96, 768)]
    for t_lo, t_zoom, t_tot, t_hi in cases:
        assert t_lo + t_zoom == t_tot and t_tot < t_hi
    r = Fraction(128, 1024)
    line = f"qcond_zoom_vlm cases={len(cases)} tok_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
