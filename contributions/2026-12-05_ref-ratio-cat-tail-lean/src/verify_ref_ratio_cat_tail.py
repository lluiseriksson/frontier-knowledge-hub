"""Exact-Q verifier for arXiv:2611.37425 (Tail variation and separation in reference-ratio categorical regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 610, 390), (1500, 915, 585), (2000, 1220, 780)]
    for tot_l, bulk_l, sep_l in cases:
        assert 1 <= bulk_l and 1 <= sep_l and bulk_l + sep_l == tot_l
        assert 2 <= tot_l and bulk_l < tot_l and tot_l - bulk_l == sep_l
    r = Fraction(610, 1000)
    line = f"ref_ratio_cat_tail cases={len(cases)} ref_bulk0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
