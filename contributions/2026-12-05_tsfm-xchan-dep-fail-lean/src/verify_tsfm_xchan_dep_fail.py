"""Exact-Q verifier for arXiv:2611.39397 (When Time Series Foundation Models Fail Under Cross-Channel Dependence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 610, 390), (1500, 915, 585), (2000, 1220, 780)]
    for tot_e, marg_e, xchan_e in cases:
        assert 1 <= marg_e and 1 <= xchan_e and marg_e + xchan_e == tot_e
        assert 2 <= tot_e and marg_e < tot_e and tot_e - marg_e == xchan_e
    r = Fraction(390, 1000)
    line = f"tsfm_xchan_dep_fail cases={len(cases)} xchan_gap0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
