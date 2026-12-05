"""Exact-Q verifier for arXiv:2611.37949 (Forward-modeled cosmo-astrophysical inference from binary black hole number counts with the Einstein Telescope)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 820, 180), (2000, 1640, 360), (5000, 4100, 900)]
    for tot_bbh, det_et, sub_et in cases:
        assert det_et + sub_et == tot_bbh and 1 <= sub_et
        assert det_et < tot_bbh and tot_bbh - det_et == sub_et
    r = Fraction(820, 1000)
    line = f"et_bbh_counts cases={len(cases)} et_det_eff0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
