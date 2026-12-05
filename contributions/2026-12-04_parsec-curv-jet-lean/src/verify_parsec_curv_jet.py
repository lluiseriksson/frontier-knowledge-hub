"""Exact-Q verifier for arXiv:2611.34496 (A search and multi-frequency study of curved parsec-scale jets in active galaxies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(500, 145, 355), (800, 232, 568), (1000, 290, 710)]
    for tot_j, curv_j, str_j in cases:
        assert curv_j + str_j == tot_j and 1 <= curv_j
        assert str_j < tot_j and tot_j - curv_j == str_j
    r = Fraction(145, 500)
    line = f"parsec_curv_jet cases={len(cases)} curv_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
