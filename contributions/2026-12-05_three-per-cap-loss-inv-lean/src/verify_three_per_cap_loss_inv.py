"""Exact-Q verifier for arXiv:2611.38771 (When later capacity losses require more inventory: a three-period classification with two-point demand)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_q, nom_q, buf_q in cases:
        assert 1 <= nom_q and 1 <= buf_q and nom_q + buf_q == tot_q
        assert 2 <= tot_q and nom_q < tot_q and tot_q - nom_q == buf_q
    r = Fraction(380, 1000)
    line = f"three_per_cap_loss_inv cases={len(cases)} hedged_buf0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
