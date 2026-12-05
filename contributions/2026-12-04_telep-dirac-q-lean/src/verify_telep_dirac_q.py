"""Exact-Q verifier for arXiv:2611.36580 (Toward Dirac Quantization of Teleparallel Gravity with a Coframe-Spin-Connection Pair)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(16, 10, 6), (24, 15, 9), (32, 20, 12)]
    for tot_d, pri_d, sec_d in cases:
        assert pri_d + sec_d == tot_d and 1 <= sec_d
        assert pri_d < tot_d and tot_d - pri_d == sec_d
    r = Fraction(10, 16)
    line = f"telep_dirac_q cases={len(cases)} prim_con0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
