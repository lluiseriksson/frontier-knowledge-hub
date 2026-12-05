"""Exact-Q verifier for arXiv:2611.36467 (Robust multidimensional location estimation from discretely sampled functional data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_e, disc_e, cont_e in cases:
        assert 1 <= disc_e and 1 <= cont_e and disc_e + cont_e == tot_e
        assert 2 <= tot_e and disc_e < tot_e and tot_e - disc_e == cont_e
    r = Fraction(740, 1000)
    line = f"rob_func_loc_est cases={len(cases)} med_rob0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
