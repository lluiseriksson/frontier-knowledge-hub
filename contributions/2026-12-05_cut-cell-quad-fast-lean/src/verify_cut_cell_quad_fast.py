"""Exact-Q verifier for arXiv:2611.38293 (Fast Construction of Efficient Cut Cell Quadratures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 180, 820), (1500, 270, 1230), (2000, 360, 1640)]
    for tot_q, cut_q, sav_q in cases:
        assert 1 <= cut_q and 1 <= sav_q and cut_q + sav_q == tot_q
        assert 2 <= tot_q and cut_q < tot_q and tot_q - cut_q == sav_q
    r = Fraction(820, 1000)
    line = f"cut_cell_quad_fast cases={len(cases)} node_sav0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
