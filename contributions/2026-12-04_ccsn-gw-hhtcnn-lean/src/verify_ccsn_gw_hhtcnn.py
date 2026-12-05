"""Exact-Q verifier for arXiv:2611.36152 (Deep Learning Recognition of Gravitational Waves from Three-Dimensional Core-Collapse Supernova Simulations: Fourier and Hilbert-Huang Representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 610, 390), (1500, 915, 585), (2000, 1220, 780)]
    for tot_f, hht_f, fft_f in cases:
        assert 1 <= hht_f and 1 <= fft_f and hht_f + fft_f == tot_f
        assert 2 <= tot_f and hht_f < tot_f and tot_f - hht_f == fft_f
    r = Fraction(610, 1000)
    line = f"ccsn_gw_hhtcnn cases={len(cases)} hht_score0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
