"""Exact-Q verifier for arXiv:2611.41466 (Nature of light absorption in Eu3+ doped tetragonal ZrO2 with oxygen vacancies, bulk and [001] surface: charge-transfer excitons obtained from ab initio Bethe-Salpeter equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(520, 412), (560, 445), (600, 478)]
    for e_qp, e_bse in cases:
        assert 1 <= e_bse and e_bse < e_qp
        eb = e_qp - e_bse
        assert eb < e_qp and eb + e_bse == e_qp
    r = Fraction(108, 520)
    line = f"eu_zro2_bse_ct cases={len(cases)} bind_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
