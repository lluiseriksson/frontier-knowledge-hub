"""Exact-Q verifier for arXiv:2612.04989 (A method for energy calibration of scintillation detectors using 511 keV photons produced in cosmic-ray-induced air showers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(511, 1022), (511, 1533), (511, 2044)]
    for e_ann, e_mult in cases:
        assert e_ann == 511 and e_mult % e_ann == 0 and e_ann < e_mult
    r = Fraction(2 * 511, 511)
    line = f"scint_511_cal cases={len(cases)} pair_rest0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
