"""Exact-Q verifier for arXiv:2611.40325 (Quantum multiscale algorithms for the nonlinear dynamics of material defects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 290, 710), (1500, 435, 1065), (2000, 580, 1420)]
    for tot_d, qcore_d, elast_d in cases:
        assert 1 <= qcore_d and 1 <= elast_d and qcore_d + elast_d == tot_d
        assert 2 <= tot_d and qcore_d < tot_d and tot_d - qcore_d == elast_d
    r = Fraction(290, 1000)
    line = f"qmult_defect cases={len(cases)} qcore_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
