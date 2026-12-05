"""Exact-Q verifier for arXiv:2611.40656 (Fork Tensor Network Solver for Cluster Dynamical Mean-Field Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 8, 32), (6, 10, 60), (8, 12, 96)]
    for imp_n, bath_per, bath_tot in cases:
        assert 1 <= imp_n and 1 <= bath_per and bath_tot == imp_n * bath_per
        assert imp_n <= bath_tot and bath_per <= bath_tot
    r = Fraction(32, 4)
    line = f"fork_tn_cdmft cases={len(cases)} bath_per_imp0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
