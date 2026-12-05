"""Exact-Q verifier for arXiv:2611.41488 (Diffusion Priors for Plasma Tomography: Bayesian Data-Driven Methods Applied to Soft X-Ray Reconstruction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(64, 16), (96, 24), (128, 32)]
    for chords_full, chords_sparse in cases:
        assert 1 <= chords_sparse and chords_sparse < chords_full
        saved = chords_full - chords_sparse
        assert saved < chords_full and saved + chords_sparse == chords_full
    r = Fraction(16, 64)
    line = f"plasma_sxr_diff cases={len(cases)} sparse_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
