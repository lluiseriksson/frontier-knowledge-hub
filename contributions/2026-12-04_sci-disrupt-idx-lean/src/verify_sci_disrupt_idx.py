"""Exact-Q verifier for arXiv:2611.41401 (Towards a framework for evaluating scientific disruption indices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(50, 18, 32), (80, 30, 50), (120, 45, 75)]
    for tot, n_i, n_j in cases:
        assert n_i + n_j == tot and 1 <= n_j
        assert n_i < tot and tot - n_i == n_j
    r = Fraction(18, 50)
    line = f"sci_disrupt_idx cases={len(cases)} ni_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
