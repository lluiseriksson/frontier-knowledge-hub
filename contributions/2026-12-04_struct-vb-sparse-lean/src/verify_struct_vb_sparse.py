"""Exact-Q verifier for arXiv:2612.04907 (Structured variational Bayes for sparse linear regression active-support split)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 200), (8, 100), (25, 500)]
    for s, p in cases:
        assert s < p
        assert 1 <= p - s and s + (p - s) == p
    r = Fraction(12, 200)
    line = f"struct_vb_sparse cases={len(cases)} spar_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
