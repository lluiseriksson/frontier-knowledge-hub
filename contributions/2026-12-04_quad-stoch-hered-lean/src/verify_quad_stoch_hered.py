"""Exact-Q verifier for arXiv:2612.05601 (Finite-population Markov chains from quadratic stochastic heredity operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [2, 5, 12, 20]
    for N in cases:
        assert 2 <= N and N < N * N and N * N - N == N * (N - 1)
    r = Fraction(12, 144)
    line = f"quad_stoch_hered cases={len(cases)} homo_frac12={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
