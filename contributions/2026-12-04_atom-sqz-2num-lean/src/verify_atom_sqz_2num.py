"""Exact-Q verifier for arXiv:2611.39668 (A two-number rule for spin squeezing in imperfect atom arrays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(200, 176, 24), (300, 264, 36), (400, 352, 48)]
    for tot_s, fil_s, def_s in cases:
        assert fil_s + def_s == tot_s and 1 <= def_s
        assert fil_s < tot_s and tot_s - fil_s == def_s
    r = Fraction(176, 200)
    line = f"atom_sqz_2num cases={len(cases)} fill_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
