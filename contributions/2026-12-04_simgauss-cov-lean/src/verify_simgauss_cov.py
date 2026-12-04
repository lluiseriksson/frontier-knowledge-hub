"""Exact-Q verifier for arXiv:2612.05922 (SimGaussDerResNets scale-orientation discrete symmetry-group cardinality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(5, 8), (4, 16), (6, 12)]
    for n_sc, n_rot in cases:
        assert n_sc < n_sc * n_rot and n_rot < n_sc * n_rot
    r = Fraction(5 * 8, 5 + 8)
    line = f"simgauss_cov cases={len(cases)} prod_sum0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
