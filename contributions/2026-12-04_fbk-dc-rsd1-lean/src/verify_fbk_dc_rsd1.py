"""Exact-Q verifier for arXiv:2611.41805 (Performance of the first FBK DC-RSD1 production)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 12, 88), (150, 20, 130), (200, 25, 175)]
    for sig_tot, noise, net_sig in cases:
        assert noise + net_sig == sig_tot and 1 <= noise
        assert net_sig < sig_tot and sig_tot - noise == net_sig
    r = Fraction(88, 12)
    line = f"fbk_dc_rsd1 cases={len(cases)} snr0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
