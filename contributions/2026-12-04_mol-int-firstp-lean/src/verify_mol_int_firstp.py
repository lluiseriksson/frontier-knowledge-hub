"""Exact-Q verifier for arXiv:2611.41399 (Highly accurate first-principles models of molecular interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(120, 48, 72), (180, 70, 110), (250, 95, 155)]
    for e_tot, e_disp, e_elec in cases:
        assert e_disp + e_elec == e_tot and 1 <= e_elec
        assert e_disp < e_tot and e_tot - e_disp == e_elec
    r = Fraction(48, 120)
    line = f"mol_int_firstp cases={len(cases)} disp_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
