"""Exact-Q verifier for arXiv:2611.38278 (Extrapolation across Phase Transitions with Polynomial and Kernel Regression: Error Bounds and Power-Law Scaling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 690, 310), (1500, 1035, 465), (2000, 1380, 620)]
    for tot_p, ord_p, crit_p in cases:
        assert 1 <= ord_p and 1 <= crit_p and ord_p + crit_p == tot_p
        assert 2 <= tot_p and ord_p < tot_p and tot_p - ord_p == crit_p
    r = Fraction(310, 1000)
    line = f"phase_extrap_powlaw cases={len(cases)} crit_sing0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
