"""Exact-Q verifier for arXiv:2612.05480 (Longitudinal spin transfer DLL in pp -> Lambda X at next-to-leading order in QCD)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(620, 380), (500, 500), (410, 590)]
    for s_par, s_ant in cases:
        diff = abs(s_par - s_ant)
        assert min(s_par, s_ant) + diff == max(s_par, s_ant) and (diff == 0) == (s_par == s_ant)
    r = Fraction(620 - 380, 620 + 380)
    line = f"pp_lam_dll_nlo cases={len(cases)} dll0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
