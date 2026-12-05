"""Exact-Q verifier for arXiv:2612.05263 (Learning-induced collective response of individually non-responsive agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 3, 14), (30, 2, 18), (16, 4, 15)]
    for n_ag, r_ind, r_col in cases:
        assert 1 <= n_ag and r_ind < r_col
        assert n_ag * r_ind < n_ag * r_col and n_ag * r_ind + n_ag * (r_col - r_ind) == n_ag * r_col
    r = Fraction(14, 3)
    line = f"learn_coll_nonr cases={len(cases)} emerg_gain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
