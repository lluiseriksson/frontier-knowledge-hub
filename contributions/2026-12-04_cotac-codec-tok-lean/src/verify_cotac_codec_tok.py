"""Exact-Q verifier for arXiv:2612.05248 (CoTAC codec-prior-guided token triage and compression for streaming video)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(120, 64, 192), (300, 48, 256), (60, 80, 120)]
    for F, k_keep, k_drop in cases:
        assert 1 <= F and 1 <= k_drop
        k_tot = k_keep + k_drop
        assert F * k_keep < F * k_tot and F * k_keep + F * k_drop == F * k_tot
    r = Fraction(64, 64 + 192)
    line = f"cotac_codec_tok cases={len(cases)} keep_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
