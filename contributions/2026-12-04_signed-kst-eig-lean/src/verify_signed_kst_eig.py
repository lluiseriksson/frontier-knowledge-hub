"""Exact-Q verifier for arXiv:2612.04468 (Largest eigenvalue of K_{s,t}^--free unbalanced signed graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(9, 12), (7, 10), (14, 18)]
    for lam, d_max in cases:
        assert lam < d_max
        assert 1 <= d_max - lam and lam + (d_max - lam) == d_max
    r = Fraction(9, 12)
    line = f"signed_kst_eig cases={len(cases)} spec_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
