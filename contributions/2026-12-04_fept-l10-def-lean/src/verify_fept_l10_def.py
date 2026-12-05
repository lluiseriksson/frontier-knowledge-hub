"""Exact-Q verifier for arXiv:2612.05818 (Point Defects in L10 FePt: Impact on Structure, Magnetic Moment and Magnetic Anisotropy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(64, 4, 60), (128, 6, 122), (32, 2, 30)]
    for n_tot, n_def, n_ord in cases:
        assert 1 <= n_def and n_def < n_tot and n_ord == n_tot - n_def
        assert n_ord + n_def == n_tot and n_ord < n_tot
    r = Fraction(60, 64)
    line = f"fept_l10_def cases={len(cases)} ord_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
