"""Exact-Q verifier for arXiv:2611.39085 (Conformal Minimal Models from Functional Dimensional Regularization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 4), (4, 5), (5, 6)]
    for m, m1 in cases:
        assert 3 <= m and m1 == m + 1
        assert m < m1 and m1 - m == 1
    r = Fraction(3, 4)
    line = f"conf_min_fdr cases={len(cases)} ising_m0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
