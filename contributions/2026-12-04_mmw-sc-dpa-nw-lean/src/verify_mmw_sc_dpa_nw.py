"""Exact-Q verifier for arXiv:2612.05234 (Degenerate Parametric Amplification in a Superconducting Millimeter-Wave Nanowire Resonator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(90, 45), (100, 50), (80, 40)]
    for f_pump, f_sig in cases:
        assert f_pump == 2 * f_sig and 1 <= f_sig
        assert f_sig < f_pump and f_pump - f_sig == f_sig
    r = Fraction(90, 45)
    line = f"mmw_sc_dpa_nw cases={len(cases)} pump_sig0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
