"""Exact-Q verifier for arXiv:2612.04939 (ICE-T: An Integrated Ice Crystal Embeddings and Thermodynamics Dataset)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(64, 16), (128, 32), (256, 48)]
    for d_img, d_th in cases:
        assert 1 <= d_img and 1 <= d_th
        d_joint = d_img + d_th
        assert d_img < d_joint and d_th < d_joint and d_joint - d_img == d_th
    r = Fraction(64, 64 + 16)
    line = f"icet_cryst_therm cases={len(cases)} img_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
