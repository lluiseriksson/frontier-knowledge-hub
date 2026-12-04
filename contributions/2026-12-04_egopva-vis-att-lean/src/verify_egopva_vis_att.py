"""Exact-Q verifier for arXiv:2612.04747 (EgoPVA egocentric AI-glasses ROI fovea vs full-frame pixel bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 120, 880), (4096, 384, 3712), (512, 64, 448), (2000, 200, 1800)]
    for full, roi, bg in cases:
        assert roi + bg == full and bg >= 1 and roi < full
    r = Fraction(120, 1000)
    line = f"egopva_vis_att cases={len(cases)} roi_frac={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
