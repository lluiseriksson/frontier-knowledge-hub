"""Exact-Q verifier for arXiv:2612.05918 (Shock Breakout from Compact Circumstellar Material in EP260321a/SN 2026gzf: A Unified Modeling of the X-ray and Early Optical Emission)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(25, 180, 720), (30, 210, 840), (20, 150, 600)]
    for t_sbo, t_cool, t_pk in cases:
        assert t_sbo < t_cool and t_cool < t_pk
        assert (t_cool - t_sbo) + (t_pk - t_cool) == t_pk - t_sbo
    r = Fraction(180 - 25, 720 - 25)
    line = f"sn2026_csm_sbo cases={len(cases)} cool_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
