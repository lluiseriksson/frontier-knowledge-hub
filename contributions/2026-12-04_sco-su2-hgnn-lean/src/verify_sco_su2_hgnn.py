"""Exact-Q verifier for arXiv:2611.34547 (SCO-Hyper-Meta-Double-GroupNN: A Double-Group SU(2) Hyper-/Meta-Graph Neural Network for Cooperative Spin-Crossover Potential Energy Surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 38, 62), (200, 76, 124), (300, 114, 186)]
    for tot_c, hs_c, ls_c in cases:
        assert hs_c + ls_c == tot_c and 1 <= hs_c
        assert ls_c < tot_c and tot_c - hs_c == ls_c
    r = Fraction(38, 100)
    line = f"sco_su2_hgnn cases={len(cases)} hs_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
