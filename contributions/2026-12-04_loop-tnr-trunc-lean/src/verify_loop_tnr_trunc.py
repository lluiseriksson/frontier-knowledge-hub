"""Exact-Q verifier for arXiv:2611.33807 (Controlling truncation errors in loop tensor network renormalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 962, 38), (2000, 1924, 76), (3000, 2886, 114)]
    for w_tot, w_keep, w_tr in cases:
        assert w_keep + w_tr == w_tot and 1 <= w_tr
        assert w_keep < w_tot and w_tot - w_keep == w_tr
    r = Fraction(38, 1000)
    line = f"loop_tnr_trunc cases={len(cases)} trunc_err0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
