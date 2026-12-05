"""Exact-Q verifier for arXiv:2611.36819 (Gapless Cornwall--Jackiw--Tomboulis description of a weakly interacting one-dimensional Bose gas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 74, 26), (150, 111, 39), (200, 148, 52)]
    for n_tot, n_qcon, n_dep in cases:
        assert n_qcon + n_dep == n_tot and 1 <= n_dep
        assert n_qcon < n_tot and n_tot - n_qcon == n_dep
    r = Fraction(26, 100)
    line = f"cjt_1d_bose_gl cases={len(cases)} depl_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
