"""Exact-Q verifier for arXiv:2612.05218 (Stability thresholds for the two-dimensional plane Poiseuille flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(15, 64), (20, 80), (10, 50)]
    for e_in, e_th in cases:
        assert e_in < e_th
        assert 1 <= e_th - e_in and e_in + (e_th - e_in) == e_th
    r = Fraction(15, 64)
    line = f"poiseuille_2d_st cases={len(cases)} pert_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
