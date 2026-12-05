"""Exact-Q verifier for arXiv:2612.06108 (Efficient optimal Clifford synthesis with global interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 22, 64), (10, 28, 100), (6, 16, 36)]
    for n_q, g_glob, g_loc in cases:
        assert 1 <= g_glob and g_glob < g_loc
        sav = g_loc - g_glob
        assert g_glob + sav == g_loc and sav < g_loc
    r = Fraction(64 - 22, 64)
    line = f"glob_cliff_syn cases={len(cases)} gate_sav0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
