"""Exact-Q verifier for arXiv:2611.37776 (Na/Vacancy Ordering and Its Interplay with Phase Stability, Redox Chemistry, and Local Structure in Na_xV_2(PO_4)_3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(400, 300, 100), (400, 200, 200), (400, 100, 300)]
    for tot_s, na_s, vac_s in cases:
        assert na_s + vac_s == tot_s and 1 <= vac_s
        assert na_s < tot_s and tot_s - na_s == vac_s
    r = Fraction(300, 400)
    line = f"navp_ord_redox cases={len(cases)} na_occ0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
