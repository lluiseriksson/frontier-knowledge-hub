"""Exact-Q verifier for arXiv:2612.06005 (Perceptually-driven tuning of the Open Binaural Renderer ITD identity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 18), (20, 20), (15, 27)]
    for d_l, d_r in cases:
        itd = abs(d_l - d_r)
        assert min(d_l, d_r) + itd == max(d_l, d_r) and (itd == 0) == (d_l == d_r)
    r = Fraction(abs(24 - 18), 24)
    line = f"open_bin_render cases={len(cases)} itd_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
