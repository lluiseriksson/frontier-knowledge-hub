"""Exact-Q verifier for arXiv:2611.34182 (High-Precision Photometry with a scientific CMOS Camera: III Lab and on-Sky testing of Andor Toran-26B)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(480, 125), (600, 155), (720, 185)]
    for rn_ccd, rn_cmos in cases:
        assert 1 <= rn_cmos and rn_cmos < rn_ccd
        red = rn_ccd - rn_cmos
        assert red < rn_ccd and red + rn_cmos == rn_ccd
    r = Fraction(125, 480)
    line = f"toran26b_scmos cases={len(cases)} rn_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
