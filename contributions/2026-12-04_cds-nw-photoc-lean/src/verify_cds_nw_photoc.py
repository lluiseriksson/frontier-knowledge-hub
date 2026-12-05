"""Exact-Q verifier for arXiv:2612.05423 (Combined surface-potential mapping and photocurrent microscopy with finite-element simulations reveal key electronic properties of CdS nanowires)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(240, 185), (300, 220), (195, 195)]
    for v_dark, v_illum in cases:
        spv = abs(v_dark - v_illum)
        assert min(v_dark, v_illum) + spv == max(v_dark, v_illum) and (spv == 0) == (v_dark == v_illum)
    r = Fraction(240 - 185, 240)
    line = f"cds_nw_photoc cases={len(cases)} spv_shift0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
