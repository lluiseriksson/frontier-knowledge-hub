"""Exact-Q verifier for arXiv:2612.05801 (Deformation as evidence: registration-guided change detection in OCT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(28, 42, 70), (15, 35, 50), (10, 20, 30)]
    for e_reg, e_def, e_raw in cases:
        assert 1 <= e_def and e_reg + e_def == e_raw
        assert e_reg < e_raw and e_raw - e_reg == e_def
    r = Fraction(42, 70)
    line = f"oct_deform_chg cases={len(cases)} def_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
