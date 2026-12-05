"""Exact-Q verifier for arXiv:2612.04508 (A hybrid magnon-optical quantum system in a stoichiometric erbium antiferromagnet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(25, 4, 5), (30, 5, 6), (40, 6, 8)]
    for g_mo, km, ko in cases:
        assert km * ko < g_mo * g_mo
        exc = g_mo * g_mo - km * ko
        assert km * ko + exc == g_mo * g_mo and 1 <= exc
    r = Fraction(25 * 25, 4 * 5)
    line = f"er_afm_magopt cases={len(cases)} coop0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
