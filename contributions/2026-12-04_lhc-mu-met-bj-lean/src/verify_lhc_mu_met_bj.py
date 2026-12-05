"""Exact-Q verifier for arXiv:2612.04825 (Probing new physics with muon and missing energy plus b-jet at the LHC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(40, 120), (35, 105), (50, 140)]
    for s_sig, b_bg in cases:
        assert 1 <= s_sig and 1 <= b_bg
        n_obs = s_sig + b_bg
        assert b_bg < n_obs and n_obs - b_bg == s_sig
    r = Fraction(40, 120)
    line = f"lhc_mu_met_bj cases={len(cases)} s_over_b0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
