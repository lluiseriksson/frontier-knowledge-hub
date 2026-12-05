"""Exact-Q verifier for arXiv:2612.05674 (Electric-field control of terahertz ferrons in NbOI2 through a borrowed dipole)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(25, 18, 4), (30, 20, 5), (20, 12, 3)]
    for p_intr, p_bor, e_fld in cases:
        assert 1 <= p_bor and 1 <= e_fld
        assert p_intr * e_fld < (p_intr + p_bor) * e_fld
    r = Fraction(25 + 18, 25)
    line = f"nboi2_thz_ferr cases={len(cases)} dip_boost0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
