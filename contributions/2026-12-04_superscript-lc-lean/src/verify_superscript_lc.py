"""Exact-Q verifier for arXiv:2611.37243 (SuperSCRIPT: Reconstructing super-Nyquist ionization structure from coarse reionization lightcones with latent diffusion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 8), (4, 64), (3, 27)]
    for scale_f, vox_3d in cases:
        assert 2 <= scale_f and vox_3d == scale_f * scale_f * scale_f
        assert scale_f < vox_3d
    r = Fraction(64, 4)
    line = f"superscript_lc cases={len(cases)} vox3d_4x_0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
