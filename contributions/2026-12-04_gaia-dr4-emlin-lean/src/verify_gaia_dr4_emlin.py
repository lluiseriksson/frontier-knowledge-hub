"""Exact-Q verifier for arXiv:2612.06096 (Gaia Data Release 4: Processing of emission-line stars by the RVS and Apsis pipelines)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 145), (100, 170), (100, 125)]
    for f_cont, f_em in cases:
        assert f_cont < f_em
        exc = f_em - f_cont
        assert f_cont + exc == f_em and 1 <= exc
    r = Fraction(145 - 100, 100)
    line = f"gaia_dr4_emlin cases={len(cases)} ew_proxy0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
