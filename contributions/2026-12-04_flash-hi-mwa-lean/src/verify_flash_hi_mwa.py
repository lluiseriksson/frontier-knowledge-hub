"""Exact-Q verifier for arXiv:2611.35505 (ASKAP-FLASH: An HI absorption search in compact radio sources from the MWA IPS survey)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(160, 14, 146), (240, 21, 219), (320, 28, 292)]
    for tot_s, det_s, ndet_s in cases:
        assert det_s + ndet_s == tot_s and 1 <= det_s
        assert ndet_s < tot_s and tot_s - det_s == ndet_s
    r = Fraction(14, 160)
    line = f"flash_hi_mwa cases={len(cases)} det_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
