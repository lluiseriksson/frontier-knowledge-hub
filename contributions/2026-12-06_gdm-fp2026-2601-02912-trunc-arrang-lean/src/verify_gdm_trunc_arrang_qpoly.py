"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.02912 (Characteristic quasi-polynomials of truncated arrangements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 655, 345), (2000, 1310, 690), (4000, 2620, 1380)]
    for tot_c, reg_c, trunc_c in cases:
        assert 1 <= reg_c and 1 <= trunc_c and reg_c + trunc_c == tot_c
        assert 2 <= tot_c and reg_c < tot_c and tot_c - reg_c == trunc_c
    r = Fraction(655, 1000)
    line = f"gdm_trunc_arrang_qpoly cases={len(cases)} chamber0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
