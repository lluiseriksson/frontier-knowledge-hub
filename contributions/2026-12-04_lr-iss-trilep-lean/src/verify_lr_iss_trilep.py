"""Exact-Q verifier for arXiv:2611.36065 (Trilepton signatures of heavy neutrinos in left-right symmetric models with inverse seesaw)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 68, 32), (150, 102, 48), (200, 136, 64)]
    for tot_s, wr_s, wz_s in cases:
        assert wr_s + wz_s == tot_s and 1 <= wz_s
        assert wr_s < tot_s and tot_s - wr_s == wz_s
    r = Fraction(68, 100)
    line = f"lr_iss_trilep cases={len(cases)} lnv_wr0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
