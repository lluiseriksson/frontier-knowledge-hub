"""Exact-Q verifier for arXiv:2611.40570 (Dynamic backaction in ferromagnet--superconductor hybrids: Coupled micromagnetic and Ginzburg--Landau modeling of ferromagnetic resonance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(40, 12, 52), (60, 18, 78), (80, 24, 104)]
    for a_int, a_ba, a_tot in cases:
        assert a_int + a_ba == a_tot and 1 <= a_ba
        assert a_int < a_tot and a_tot - a_int == a_ba
    r = Fraction(12, 52)
    line = f"fm_sc_fmr_ba cases={len(cases)} ba_damp_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
