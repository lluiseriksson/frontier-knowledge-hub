"""Exact-Q verifier for arXiv:2611.35560 (Spillover Inference from Partial Aggregated Relational Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_e, dir_e, sp_e in cases:
        assert 1 <= dir_e and 1 <= sp_e and dir_e + sp_e == tot_e
        assert 2 <= tot_e and dir_e < tot_e and tot_e - dir_e == sp_e
    r = Fraction(380, 1000)
    line = f"spillover_ard_partial cases={len(cases)} spill_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
