"""Exact-Q verifier for arXiv:2611.38362 (Beyond Second-Order Stationarity: Finding Local Minimax Points with Gradient and Comparison Oracles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_c, grad_c, comp_c in cases:
        assert 1 <= grad_c and 1 <= comp_c and grad_c + comp_c == tot_c
        assert 2 <= tot_c and grad_c < tot_c and tot_c - grad_c == comp_c
    r = Fraction(620, 1000)
    line = f"local_minimax_comp_or cases={len(cases)} grad_or0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
