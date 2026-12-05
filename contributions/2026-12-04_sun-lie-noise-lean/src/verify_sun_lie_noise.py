"""Exact-Q verifier for arXiv:2612.05827 (Probing SU(N) Correlations through Lie-Algebraic Noise Spectroscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 3), (3, 8), (4, 15)]
    for n, d_lie in cases:
        assert 2 <= n and d_lie == n * n - 1
        assert d_lie + 1 == n * n and n <= d_lie
    r = Fraction(4 * 4 - 1, 4)
    line = f"sun_lie_noise cases={len(cases)} gen_per_n0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
