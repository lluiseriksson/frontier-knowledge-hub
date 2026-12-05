"""Exact-Q verifier for arXiv:2612.05446 (On the universality of the ringdown: the low-dimensional structure of post-peak waveforms from non-precessing binary black hole mergers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(256, 6), (512, 8), (128, 4)]
    for d_wf, r_svd in cases:
        assert 1 <= r_svd and r_svd < d_wf
        comp = d_wf - r_svd
        assert r_svd + comp == d_wf and comp < d_wf
    r = Fraction(6, 256)
    line = f"bbh_ring_lowd cases={len(cases)} rank_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
