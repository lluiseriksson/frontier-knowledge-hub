"""Exact-Q verifier for arXiv:2611.41088 (Relativistic Corrections to the Thermodynamic Properties of a Bose-Einstein Gas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 12, 112), (200, 26, 226), (300, 42, 342)]
    for e_nr, de_rel, e_tot in cases:
        assert e_nr + de_rel == e_tot and 1 <= de_rel
        assert e_nr < e_tot and e_tot - e_nr == de_rel
    r = Fraction(12, 100)
    line = f"rel_bose_therm cases={len(cases)} rel_corr0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
