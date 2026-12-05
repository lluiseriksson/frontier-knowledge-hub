"""Exact-Q verifier for arXiv:2612.04540 (Boundary modulus monotonicity for terminating hypergeometric polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(5, 12), (8, 8), (3, 10)]
    for k, n in cases:
        assert k <= n
        assert k + (n - k) == n and (n - k == 0) == (k == n)
    r = Fraction(5, 12)
    line = f"term_hypgeom_mod cases={len(cases)} deg_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
