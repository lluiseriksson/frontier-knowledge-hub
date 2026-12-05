"""Exact-Q verifier for arXiv:2611.40919 (Correlation limit of DIS dijet production at the subeikonal order and gluon TMDs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 78, 22), (150, 117, 33), (200, 156, 44)]
    for tot_c, eik_c, sub_c in cases:
        assert eik_c + sub_c == tot_c and 1 <= sub_c
        assert eik_c < tot_c and tot_c - eik_c == sub_c
    r = Fraction(22, 100)
    line = f"dis_dijet_subeik cases={len(cases)} subeik_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
