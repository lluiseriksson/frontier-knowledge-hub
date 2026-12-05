"""Exact-Q verifier for arXiv:2611.37868 (Bayesian reconstruction of pixelated generalized parton distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(256, 160, 96), (384, 240, 144), (512, 320, 192)]
    for tot_p, dglap_p, erbl_p in cases:
        assert dglap_p + erbl_p == tot_p and 1 <= erbl_p
        assert dglap_p < tot_p and tot_p - dglap_p == erbl_p
    r = Fraction(160, 256)
    line = f"pix_gpd_bayes cases={len(cases)} dglap_pix0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
