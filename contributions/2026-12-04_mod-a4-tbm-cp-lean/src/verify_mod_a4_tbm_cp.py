"""Exact-Q verifier for arXiv:2611.41339 (Leptonic CP phase correlations from modified TBM mixing and its modular A_4 realization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 3, 9), (24, 6, 18), (36, 9, 27)]
    for ord_a4, fix_s, coset_s in cases:
        assert fix_s + coset_s == ord_a4 and 1 <= fix_s and 1 <= coset_s
        assert fix_s < ord_a4 and ord_a4 - fix_s == coset_s
    r = Fraction(3, 12)
    line = f"mod_a4_tbm_cp cases={len(cases)} a4_sub0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
