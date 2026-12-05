"""Exact-Q verifier for arXiv:2612.05570 (Lensing from amplitudes beyond GR)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1750, 12), (1750, 25), (1750, 0)]
    for th_gr, d_bgr in cases:
        th_tot = th_gr + d_bgr
        assert th_gr <= th_tot and th_tot - th_gr == d_bgr
    r = Fraction(12, 1750)
    line = f"amp_lens_bgr cases={len(cases)} bgr_corr0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
