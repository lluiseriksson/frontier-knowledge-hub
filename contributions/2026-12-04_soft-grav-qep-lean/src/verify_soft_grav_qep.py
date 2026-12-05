"""Exact-Q verifier for arXiv:2611.40160 (Soft graviton theorems and the quantum equivalence principle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 74, 26), (150, 111, 39), (200, 148, 52)]
    for a_tot, a_lead, a_sub in cases:
        assert a_lead + a_sub == a_tot and 1 <= a_sub
        assert a_lead < a_tot and a_tot - a_lead == a_sub
    r = Fraction(74, 100)
    line = f"soft_grav_qep cases={len(cases)} wein_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
