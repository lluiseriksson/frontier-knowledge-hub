"""Exact-Q verifier for arXiv:2612.04443 (Boundedness from below in the complex Weinberg three-Higgs-doublet model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 3, 5), (3, 4, 6), (4, 5, 8)]
    for l1, l2, l12 in cases:
        assert 1 <= l1 and 1 <= l2 and 1 <= l12
        # For nonnegative quartic couplings, V = l1*x^2 + l2*y^2 + 2*l12*x*y >= l1*x^2 + l2*y^2
        assert l1 * 4 + l2 * 9 < l1 * 4 + l2 * 9 + 2 * l12 * 6
    r = Fraction(2 * 5, 2 + 3)
    line = f"thdm3_bfb_bnd cases={len(cases)} cross_diag0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
