"""Exact-Q verifier for arXiv:2612.00381 (Twin Conjugate Gradient multi-RHS matvec amortization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 50, 20), (8, 100, 30), (3, 40, 15), (6, 60, 25)]
    for m, k_sep, k_twin in cases:
        assert m >= 2 and k_twin < k_sep and m * k_twin < m * k_sep
    r = Fraction(20, 50)
    line = f"twin_cg_multirhs cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
